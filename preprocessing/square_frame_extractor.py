from __future__ import annotations

import argparse
from pathlib import Path

import cv2
import numpy as np


BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = BASE_DIR / "data" / "jb_page1.png"
DEFAULT_OUTPUT_DIR = BASE_DIR / "processed"


def load_color_image(image_path: Path) -> np.ndarray:
    image = cv2.imread(str(image_path), cv2.IMREAD_UNCHANGED)
    if image is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")

    if image.ndim == 2:
        return cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)

    if image.shape[2] == 4:
        return cv2.cvtColor(image, cv2.COLOR_BGRA2BGR)

    return image


def find_panel_boxes(image: np.ndarray, threshold: int = 200, min_area: int = 12_000) -> list[tuple[int, int, int, int]]:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, mask = cv2.threshold(gray, threshold, 255, cv2.THRESH_BINARY_INV)

    component_count, _, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)

    boxes: list[tuple[int, int, int, int]] = []
    for component_index in range(1, component_count):
        x, y, width, height, area = stats[component_index]
        if area < min_area:
            continue

        boxes.append((int(x), int(y), int(width), int(height)))

    return sort_boxes_reading_order(boxes)


def sort_boxes_reading_order(boxes: list[tuple[int, int, int, int]], row_tolerance: int = 35) -> list[tuple[int, int, int, int]]:
    sorted_by_position = sorted(boxes, key=lambda box: (box[1], box[0]))
    rows: list[list[tuple[int, int, int, int]]] = []

    for box in sorted_by_position:
        if not rows or abs(box[1] - rows[-1][0][1]) > row_tolerance:
            rows.append([box])
            continue

        rows[-1].append(box)

    reading_order: list[tuple[int, int, int, int]] = []
    for row in rows:
        reading_order.extend(sorted(row, key=lambda box: box[0]))

    return reading_order


def expand_box(box: tuple[int, int, int, int], image_shape: tuple[int, int, int], padding: int = 6) -> tuple[int, int, int, int]:
    x, y, width, height = box
    max_height, max_width = image_shape[:2]

    left = max(x - padding, 0)
    top = max(y - padding, 0)
    right = min(x + width + padding, max_width)
    bottom = min(y + height + padding, max_height)

    return left, top, right, bottom


def save_panels(image: np.ndarray, boxes: list[tuple[int, int, int, int]], output_dir: Path, stem: str) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    saved_paths: list[Path] = []

    for panel_index, box in enumerate(boxes):
        left, top, right, bottom = expand_box(box, image.shape)
        panel = image[top:bottom, left:right]

        output_path = output_dir / f"{stem}_panel_{panel_index}.png"
        cv2.imwrite(str(output_path), panel)
        saved_paths.append(output_path)

    return saved_paths


def extract_panels(image_path: Path, output_dir: Path) -> list[Path]:
    image = load_color_image(image_path)
    boxes = find_panel_boxes(image)

    if not boxes:
        raise RuntimeError(f"No panel frames were detected in {image_path}")

    return save_panels(image, boxes, output_dir, image_path.stem)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Extract comic page frames without changing their colors.")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT, help="Path to the comic page image.")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR, help="Directory for extracted panels.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    saved_paths = extract_panels(args.input.resolve(), args.output_dir.resolve())

    print(f"Saved {len(saved_paths)} panels to {args.output_dir.resolve()}")
    for path in saved_paths:
        print(path)


if __name__ == "__main__":
    main()
