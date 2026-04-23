import cv2
import os

INPUT_DIR = "./data"
OUTPUT_DIR = "processed"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def process_image(image_path, output_prefix):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Edge detection
    edges = cv2.Canny(gray, 50, 150)

    # Strengthen panel borders
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5,5))
    dilated = cv2.dilate(edges, kernel, iterations=2)

    # Find contours (panels)
    contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    panel_id = 0
    panels = []

    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)

        # Filter noise
        if w > 120 and h > 120:
            panels.append((x, y, w, h))

    # Sort panels (top-to-bottom, left-to-right)
    panels = sorted(panels, key=lambda b: (b[1], b[0]))

    for (x, y, w, h) in panels:
        panel = img[y:y+h, x:x+w]

        # Resize to model-friendly size
        panel = cv2.resize(panel, (512, 512))

        # Convert to grayscale (optional but good for consistency)
        panel = cv2.cvtColor(panel, cv2.COLOR_BGR2GRAY)

        output_path = os.path.join(OUTPUT_DIR, f"{output_prefix}_panel_{panel_id}.png")
        cv2.imwrite(output_path, panel)

        panel_id += 1

    print(f"{output_prefix}: Extracted {panel_id} panels")


def run_pipeline():
    for file in os.listdir(INPUT_DIR):
        if file.endswith(".png") or file.endswith(".jpg"):
            path = os.path.join(INPUT_DIR, file)
            name = os.path.splitext(file)[0]

            process_image(path, name)


if __name__ == "__main__":
    run_pipeline()