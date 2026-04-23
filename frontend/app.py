import base64
import html
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


APP_TITLE = "Comic to Video Generator"
APP_SUBTITLE = (
    "A polished demo UI that simulates uploading a comic page, previews panels, "
    "and reveals a finished video on demand."
)

BASE_DIR = Path(__file__).resolve().parent.parent
DEMO_VIDEO = BASE_DIR / "animated-clip2.mp4"
ANIME_PANELS = [
    BASE_DIR / "processed" / "ds_manga_page1_panel_0.png",
    BASE_DIR / "processed" / "ds_manga_page1_panel_1.png",
    BASE_DIR / "processed" / "ds_manga_page2_panel_0.png",
    BASE_DIR / "processed" / "ds_manga_page2_panel_1.png",
    BASE_DIR / "processed" / "ds_manga_page2_panel_2.png",
    BASE_DIR / "processed" / "ds_manga_page3_panel_0.png",
]
COMIC_PANELS = [
    BASE_DIR / "processed" / "jb_page1_panel_0.png",
    BASE_DIR / "processed" / "jb_page1_panel_1.png",
    BASE_DIR / "processed" / "jb_page1_panel_2.png",
    BASE_DIR / "processed" / "jb_page1_panel_3.png",
    BASE_DIR / "processed" / "jb_page1_panel_4.png",
    BASE_DIR / "processed" / "jb_page1_panel_5.png",
    BASE_DIR / "processed" / "jb_page1_panel_6.png",
]

ANIME_CAPTIONS = {
    "ds_manga_page1_panel_0.png": (
        "Character(s): Tanjiro Kamado (checkered haori, scar, intense eyes)\\n"
        "Action & Pose: Tanjiro leans forward with his sword raised, body twisted into an attacking angle.\\n"
        "Emotion & Energy: Furious, determined, and explosive.\\n"
        "Dialogue: \"Tanjiro: I WILL CUT YOUR HEAD OFF RIGHT NOW!!\"\\n"
        "Context: He directly challenges Akaza, signaling a high-stakes clash."
    ),
    "ds_manga_page1_panel_1.png": (
        "Character(s): Zenitsu Agatsuma (yellow hair, panic expression).\\n"
        "Action & Pose: Zenitsu turns toward Tanjiro with raised hands, visibly reacting to his outburst.\\n"
        "Emotion & Energy: Shocked, anxious, and frustrated.\\n"
        "Dialogue: \"Zenitsu: WHY WOULD YOU CALL HIS NAME OUT LIKE THAT, MORON...!!\"\\n"
        "Context: He warns Tanjiro that reckless shouting could make the situation worse."
    ),
    "ds_manga_page2_panel_0.png": (
        "Character(s): Tanjiro and opposing demon forces in close confrontation.\\n"
        "Action & Pose: Fighters square up at close range, with guard-up stances and forward pressure.\\n"
        "Emotion & Energy: Tense and combative.\\n"
        "Dialogue: \"Battle shouts and short tactical calls dominate the exchange.\"\\n"
        "Context: This frame builds the transition from verbal challenge into direct combat."
    ),
    "ds_manga_page2_panel_1.png": (
        "Character(s): Main fighters in motion (Tanjiro-centered action beat).\\n"
        "Action & Pose: Motion lines and angled composition suggest a fast dash or strike setup.\\n"
        "Emotion & Energy: Urgent and kinetic.\\n"
        "Dialogue: \"Minimal speech; movement and impact cues drive the panel.\"\\n"
        "Context: A transitional beat linking one attack pattern to the next sequence."
    ),
    "ds_manga_page2_panel_2.png": (
        "Character(s): Combatants locked in a decisive exchange.\\n"
        "Action & Pose: Close-quarter framing highlights weapon direction and reaction timing.\\n"
        "Emotion & Energy: Determined, high-pressure, and relentless.\\n"
        "Dialogue: \"Brief, intense lines emphasize resolve under pressure.\"\\n"
        "Context: The momentum peaks here before the sequence resolves."
    ),
    "ds_manga_page3_panel_0.png": (
        "Character(s): Tanjiro and allies as the immediate clash settles.\\n"
        "Action & Pose: Final posture suggests completion of one attack cycle and readiness for the next.\\n"
        "Emotion & Energy: Focused, battle-worn, but unbroken.\\n"
        "Dialogue: \"The exchange closes with determined closing words and heavy breathing beats.\"\\n"
        "Context: A closing panel that hands off naturally into the next action chapter."
    ),
}

COMIC_CAPTIONS = {
    "jb_page1_panel_0.png": (
        "Character(s): Baloo (brown bear) beside collapsing temple blocks.\\n"
        "Action & Pose: Baloo is thrown backward mid-fall as stone blocks crash down.\\n"
        "Emotion & Energy: Startled, chaotic, high-impact.\\n"
        "Dialogue: \"CRACK!\" and \"WHIT!\" sound effects.\\n"
        "Context: A sudden structural collapse begins the action sequence."
    ),
    "jb_page1_panel_1.png": (
        "Character(s): Baloo and King Louie at a crumbling temple wall.\\n"
        "Action & Pose: More masonry breaks apart while Baloo tumbles away from impact.\\n"
        "Emotion & Energy: Frantic and destructive.\\n"
        "Dialogue: \"CRACK!\" and \"CRUNCH!\" sound effects.\\n"
        "Context: The collapse intensifies and spreads across the structure."
    ),
    "jb_page1_panel_2.png": (
        "Character(s): King Louie and Baloo in front of a temple platform.\\n"
        "Action & Pose: King Louie recoils while debris falls and Baloo watches from the side.\\n"
        "Emotion & Energy: Panic mixed with disbelief.\\n"
        "Dialogue: \"RUMBLE!!\" and \"MY TEMPLE!\"\\n"
        "Context: King Louie realizes his temple is being destroyed."
    ),
    "jb_page1_panel_3.png": (
        "Character(s): King Louie, Baloo, and Mowgli.\\n"
        "Action & Pose: King Louie thrusts Mowgli toward Baloo while saying \"HERE!\"\\n"
        "Emotion & Energy: Urgent but protective handoff.\\n"
        "Dialogue: \"HERE!\"\\n"
        "Context: Mowgli is transferred to safety during the chaos."
    ),
    "jb_page1_panel_4.png": (
        "Character(s): King Louie under falling stone and beams.\\n"
        "Action & Pose: He braces overhead and physically holds up collapsing rubble.\\n"
        "Emotion & Energy: Strained, painful effort.\\n"
        "Dialogue: \"UGH!\"\\n"
        "Context: King Louie buys time by supporting the collapsing structure."
    ),
    "jb_page1_panel_5.png": (
        "Character(s): Baloo and a group of monkeys carrying Mowgli.\\n"
        "Action & Pose: Monkeys run in formation with Mowgli while Baloo pursues from behind.\\n"
        "Emotion & Energy: Fast pursuit and rising urgency.\\n"
        "Dialogue: No spoken bubble, momentum shown through movement.\\n"
        "Context: The chase continues through jungle terrain."
    ),
    "jb_page1_panel_6.png": (
        "Character(s): Baloo, Mowgli, and fleeing monkeys.\\n"
        "Action & Pose: Baloo swings Mowgli and strikes into the monkey group.\\n"
        "Emotion & Energy: Comedic impact and forceful rescue beat.\\n"
        "Dialogue: \"OOF!\" and \"WHAM!\"\\n"
        "Context: Baloo interrupts the abduction with a heavy counterattack."
    ),
}

STORY_CONFIG = {
    "anime": {
        "panels": ANIME_PANELS,
        "panel_title": "Demon Slayer panel preview",
        "panel_caption": "Hover a panel to reveal Generate Caption, then click to read the hardcoded description.",
        "status": "Loaded: Demon Slayer",
        "video": BASE_DIR / "ds-final2.mp4",
        "captions": ANIME_CAPTIONS,
    },
    "comic": {
        "panels": COMIC_PANELS,
        "panel_title": "Jungle Book panel preview",
        "panel_caption": "Hover a panel to reveal Generate Caption, then click to read the hardcoded description.",
        "status": "Loaded: Jungle Book",
        "video": BASE_DIR / "jb_final1.mp4",
        "captions": COMIC_CAPTIONS,
    },
}


def image_to_base64(image_path: Path) -> str:
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")


def initialize_state() -> None:
    defaults = {
        "panels_visible": False,
        "video_visible": False,
        "demo_video_visible": False,
        "uploaded_story": "",
    }
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


def apply_styles() -> None:
    st.markdown(
        """
        <style>
            .stApp {
                color: #241d16;
                background:
                    radial-gradient(circle at top left, rgba(255, 245, 225, 0.95), transparent 35%),
                    linear-gradient(180deg, #f8f3ea 0%, #f2ece2 100%);
            }

            .stApp p,
            .stApp li,
            .stApp label,
            .stApp span,
            .stApp div,
            .stApp h1,
            .stApp h2,
            .stApp h3,
            .stApp h4,
            .stApp h5,
            .stApp h6 {
                color: #241d16;
            }

            .stApp .stCaption,
            .stApp .stMarkdown,
            .stApp .stMarkdown p {
                color: #5b4c3f;
            }

            .stApp h1,
            .stApp h2,
            .stApp h3,
            .stApp h4,
            .stApp h5,
            .stApp h6 {
                font-weight: 800;
                color: #17120f;
            }

            .hero-card, .section-card {
                background: rgba(255, 255, 255, 0.82);
                border: 1px solid rgba(20, 20, 20, 0.08);
                border-radius: 22px;
                padding: 1.2rem 1.35rem;
                box-shadow: 0 18px 50px rgba(31, 28, 22, 0.08);
                backdrop-filter: blur(8px);
            }

            .hero-title {
                font-size: 3rem;
                line-height: 1.05;
                font-weight: 800;
                color: #1f1a14;
                margin-bottom: 0.35rem;
            }

            .hero-badge {
                display: inline-block;
                padding: 0.35rem 0.75rem;
                border-radius: 999px;
                background: #f6dfbd;
                color: #5b3f1f;
                font-size: 0.8rem;
                letter-spacing: 0.06em;
                text-transform: uppercase;
                margin-bottom: 0.75rem;
                border: 1px solid rgba(91, 63, 31, 0.12);
            }

            .hero-copy {
                color: #4a3d31;
                font-size: 1.02rem;
                line-height: 1.65;
                max-width: 62ch;
            }

            .stat-grid {
                display: grid;
                grid-template-columns: repeat(2, minmax(0, 1fr));
                gap: 0.8rem;
                margin-top: 0.3rem;
            }

            .stat-box {
                background: linear-gradient(180deg, #fffaf1 0%, #f7ead6 100%);
                border: 1px solid rgba(90, 65, 27, 0.12);
                border-radius: 18px;
                padding: 0.9rem;
            }

            .stat-label {
                font-size: 0.78rem;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                color: #7a5d38;
            }

            .stat-value {
                font-size: 1.25rem;
                font-weight: 800;
                color: #1f1a14;
                margin-top: 0.2rem;
            }

            .panel-frame {
                background: #ffffff;
                border: 1px solid rgba(20, 20, 20, 0.08);
                border-radius: 18px;
                padding: 0.6rem;
                box-shadow: 0 12px 28px rgba(31, 28, 22, 0.08);
                height: 100%;
            }

            .panel-caption {
                margin-top: 0.55rem;
                font-size: 0.9rem;
                color: #4f4339;
                text-align: center;
            }

            .section-card .stSubheader,
            .section-card h2,
            .section-card h3,
            .section-card h4,
            .section-card h5,
            .section-card h6 {
                color: #17120f !important;
            }

            .section-card .stCaption,
            .section-card .stMarkdown p,
            .section-card p {
                color: #5d5145 !important;
            }

            div[data-testid="stFileUploaderDropzone"] * {
                color: #241d16 !important;
            }

            div[data-testid="stFileUploaderDropzone"] button,
            div[data-testid="stFileUploaderDropzone"] [role="button"] {
                display: none !important;
            }

            div[data-testid="stFileUploaderDropzone"]::before {
                content: "Drop an image or PDF here";
                display: block;
                color: #5d5145;
                font-weight: 700;
                font-size: 0.95rem;
                margin-bottom: 0.35rem;
            }

            div[data-testid="stFileUploaderDropzone"] small,
            div[data-testid="stFileUploaderDropzone"] span {
                color: #5d5145 !important;
            }

            div[data-testid="stFileUploaderDropzone"] {
                border: 1.5px dashed rgba(63, 45, 20, 0.18);
                border-radius: 18px;
                background: rgba(255, 247, 234, 0.92);
                box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.6);
            }

            div[data-testid="stFileUploaderDropzone"] section {
                padding-top: 0.25rem;
            }

            div.stButton > button {
                width: 100%;
                border-radius: 999px;
                border: none;
                padding: 0.75rem 1.05rem;
                font-weight: 700;
                background: linear-gradient(135deg, #d2691e 0%, #f39c38 100%);
                color: white;
                box-shadow: 0 14px 30px rgba(210, 105, 30, 0.25);
            }

            div.stButton > button:hover {
                background: linear-gradient(135deg, #bc5b17 0%, #ea8b23 100%);
                color: white;
            }

            .status-pill {
                display: inline-block;
                padding: 0.35rem 0.7rem;
                border-radius: 999px;
                background: rgba(35, 130, 90, 0.12);
                color: #16573a;
                font-size: 0.82rem;
                font-weight: 700;
            }

            .stInfo,
            .stSuccess,
            .stWarning,
            .stError {
                color: #241d16;
            }

            .video-shell {
                max-width: 760px;
                margin: 0 auto;
            }

            .video-shell video {
                width: 100% !important;
                max-width: 760px !important;
                height: auto !important;
                border-radius: 18px;
                box-shadow: 0 12px 28px rgba(31, 28, 22, 0.10);
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_header() -> None:
    left, right = st.columns([1.6, 1.0], vertical_alignment="center")
    with left:
        st.markdown('<div class="hero-badge">Demo Interface</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="hero-title">{APP_TITLE}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="hero-copy">{APP_SUBTITLE}</div>', unsafe_allow_html=True)
    with right:
        st.markdown(
            """
            <div class="hero-card">
                <div class="stat-grid">
                    <div class="stat-box">
                        <div class="stat-label">Step 1</div>
                        <div class="stat-value">Upload</div>
                    </div>
                    <div class="stat-box">
                        <div class="stat-label">Step 2</div>
                        <div class="stat-value">Generate</div>
                    </div>
                </div>
                <div style="margin-top: 0.9rem; color: #635446; line-height: 1.5;">
                    Panels and video are hardcoded for a polished front-end demo.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_upload_section() -> None:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Choose an upload type")
    st.caption("Use one of the buttons below to load the matching hardcoded panels and video.")

    anime_col, comic_col, status_col = st.columns([1, 1, 4], gap="small", vertical_alignment="center")
    with anime_col:
        anime_clicked = st.button("Upload Anime")
    with comic_col:
        comic_clicked = st.button("Upload Comic")
    with status_col:
        if st.session_state.uploaded_story:
            story_label = "Loaded: Demon Slayer" if st.session_state.uploaded_story == "anime" else "Loaded: Jungle Book"
            st.markdown(f'<span class="status-pill">{story_label}</span>', unsafe_allow_html=True)
        else:
            st.markdown('<span class="status-pill">Waiting for upload</span>', unsafe_allow_html=True)

    if anime_clicked:
        st.session_state.panels_visible = True
        st.session_state.video_visible = False
        st.session_state.demo_video_visible = False
        st.session_state.uploaded_story = "anime"
        st.success("Anime selected. Showing Demon Slayer panels and video.")

    if comic_clicked:
        st.session_state.panels_visible = True
        st.session_state.video_visible = False
        st.session_state.demo_video_visible = False
        st.session_state.uploaded_story = "comic"
        st.success("Comic selected. Showing Jungle Book panels and video.")

    st.markdown("</div>", unsafe_allow_html=True)


def render_panel_grid() -> None:
    if not st.session_state.panels_visible or not st.session_state.uploaded_story:
        return

    story = STORY_CONFIG[st.session_state.uploaded_story]

    st.write("")
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader(story["panel_title"])
    st.caption(story["panel_caption"])

    valid_panels = [panel for panel in story["panels"] if panel.exists()]
    if not valid_panels:
        st.error("No panel assets were found in the processed folder.")
        st.markdown("</div>", unsafe_allow_html=True)
        return

    story_key = st.session_state.uploaded_story
    card_markup = []
    for index, panel_path in enumerate(valid_panels, start=1):
        panel_name = panel_path.name
        caption_text = story["captions"].get(
            panel_name,
            "Caption placeholder: this panel is part of the hardcoded preview set.",
        )
        safe_caption = html.escape(caption_text)
        safe_title = html.escape(panel_path.stem.replace("_", " ").title())
        panel_base64 = image_to_base64(panel_path)
        caption_id = f"{story_key}-caption-{index}"

        card_markup.append(
            f"""
            <article class="panel-card">
                <div class="panel-visual">
                    <img src="data:image/png;base64,{panel_base64}" alt="{safe_title}" />
                    <button class="caption-btn" type="button" onclick="toggleCaption('{caption_id}')">
                        Generate Caption
                    </button>
                </div>
                <div class="panel-caption-title">{safe_title}</div>
                <div id="{caption_id}" class="panel-caption-detail">{safe_caption}</div>
            </article>
            """
        )

    row_count = (len(valid_panels) + 2) // 3
    component_height = max(330, row_count * 390)

    components.html(
        f"""
        <style>
            .panel-grid {{
                display: grid;
                grid-template-columns: repeat(3, minmax(0, 1fr));
                gap: 18px;
                align-items: start;
            }}

            .panel-card {{
                background: #ffffff;
                border: 1px solid rgba(20, 20, 20, 0.08);
                border-radius: 18px;
                padding: 10px;
                box-shadow: 0 12px 28px rgba(31, 28, 22, 0.08);
            }}

            .panel-visual {{
                position: relative;
                border-radius: 12px;
                overflow: hidden;
                background: #000;
            }}

            .panel-visual img {{
                width: 100%;
                aspect-ratio: 1 / 1;
                object-fit: cover;
                display: block;
            }}

            .caption-btn {{
                position: absolute;
                left: 50%;
                top: 50%;
                transform: translate(-50%, -50%);
                border: none;
                border-radius: 999px;
                padding: 10px 14px;
                font-weight: 700;
                color: #fff;
                background: linear-gradient(135deg, #d2691e 0%, #f39c38 100%);
                box-shadow: 0 10px 22px rgba(210, 105, 30, 0.35);
                opacity: 0;
                pointer-events: none;
                transition: opacity 0.2s ease;
                cursor: pointer;
            }}

            .panel-visual:hover .caption-btn {{
                opacity: 1;
                pointer-events: auto;
            }}

            .panel-caption-title {{
                margin-top: 10px;
                font-size: 0.9rem;
                color: #4f4339;
                text-align: center;
                font-weight: 700;
            }}

            .panel-caption-detail {{
                margin-top: 10px;
                display: none;
                background: #fff9f0;
                border: 1px solid rgba(90, 65, 27, 0.18);
                border-radius: 10px;
                padding: 10px;
                font-size: 0.86rem;
                line-height: 1.5;
                color: #4a3d31;
                white-space: pre-line;
            }}

            @media (max-width: 900px) {{
                .panel-grid {{
                    grid-template-columns: repeat(2, minmax(0, 1fr));
                }}
            }}

            @media (max-width: 620px) {{
                .panel-grid {{
                    grid-template-columns: 1fr;
                }}
            }}
        </style>

        <section class="panel-grid">
            {''.join(card_markup)}
        </section>

        <script>
            function toggleCaption(captionId) {{
                const target = document.getElementById(captionId);
                if (!target) return;
                target.style.display = target.style.display === "block" ? "none" : "block";
            }}
        </script>
        """,
        height=component_height,
        scrolling=True,
    )

    st.markdown("</div>", unsafe_allow_html=True)


def render_video_section() -> None:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Generate video")
    st.caption("Click Generate Video after upload, or Demo Videos to instantly play animated-clip1.")

    generate_col, demo_col, _ = st.columns([1, 1, 4], gap="small")
    with generate_col:
        generate_clicked = st.button("Generate Video", disabled=not st.session_state.panels_visible)
    with demo_col:
        demo_clicked = st.button("Demo Videos")

    if generate_clicked:
        st.session_state.video_visible = True
        st.session_state.demo_video_visible = False

    if demo_clicked:
        st.session_state.demo_video_visible = True
        st.session_state.video_visible = False

    if st.session_state.demo_video_visible:
        video_path = DEMO_VIDEO
    elif st.session_state.video_visible and st.session_state.uploaded_story:
        video_path = STORY_CONFIG[st.session_state.uploaded_story]["video"]
    else:
        video_path = None

    if video_path:
        if not video_path.exists():
            st.error(f"Video file not found: {video_path.name}")
            st.markdown("</div>", unsafe_allow_html=True)
            return

        with open(video_path, "rb") as video_file:
            video_base64 = base64.b64encode(video_file.read()).decode("utf-8")

        components.html(
            f"""
            <div style="max-width: 760px; margin: 0 auto;">
                <video
                    controls
                    autoplay
                    loop
                    muted
                    playsinline
                    style="width: 100%; max-width: 760px; height: 430px; object-fit: contain; border-radius: 18px; box-shadow: 0 12px 28px rgba(31, 28, 22, 0.10); background: #000;"
                >
                    <source src="data:video/mp4;base64,{video_base64}" type="video/mp4" />
                </video>
            </div>
            """,
            height=470,
        )
    elif not st.session_state.panels_visible:
        st.info("Upload a file first to unlock the video preview.")

    st.markdown("</div>", unsafe_allow_html=True)


def main() -> None:
    st.set_page_config(page_title=APP_TITLE, page_icon="🎬", layout="wide")
    initialize_state()
    apply_styles()

    render_header()
    st.write("")
    render_upload_section()
    st.write("")
    render_panel_grid()
    st.write("")
    render_video_section()


if __name__ == "__main__":
    main()