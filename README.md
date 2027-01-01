# Qwen-Image-3.5-Free-Desktop

Desktop studio wrapper and Python workflow CLI (`v3.5.0`) built for **Qwen-Image 3.5**, combining unified text-to-image synthesis with pixel-consistent multi-turn editing, 10-slot reference blending, native transparent RGBA outputs, and precision multilingual text rendering.

<img width="752" height="394" alt="image" src="https://github.com/user-attachments/assets/a28064ab-1e80-4f3a-9468-36dc30e762e7" />


<img width="1280" height="720" alt="images1" src="https://github.com/user-attachments/assets/9346b0c2-51cb-4c12-a31b-a64ff9eaff2a" />

## Multi-Turn Consistent Editing and Native RGBA Pipeline

- **100-turn identity preservation**: Enables `consistent_edit` session tracking so facial geometry, product labels, and scene layout stay locked across iterative refinements.
- **10-reference visual mixer**: Combine up to ten subject, garment, style, and background references into a single compositional prompt request.
- **Native RGBA alpha cutouts**: Render studio icons, stickers, and isolated assets directly to transparent PNG or WebP without external matting passes.
- **Multilingual typography engine**: Clean character layout for English, Chinese, and Cyrillic posters, signage, and editorial overlays with agentic prompt expansion.

<img width="1600" height="952" alt="images2" src="https://github.com/user-attachments/assets/1fa715a0-f6c5-4246-a265-80c0c71d2b24" />

## Studio Interface and Python Session CLI


The `files/` directory includes a runnable zero-dependency Python package `qwen_image_studio` (`pyproject.toml`, `qwen_image_studio/session.py`, `qwen_image_studio/cli.py`) to construct validated multi-turn edit manifests, check reference-slot caps, and compute output aspect ratios.

<img width="596" height="335" alt="image" src="https://github.com/user-attachments/assets/5ba85b7e-c32e-4c96-97d6-1069301e1d78" />
