# MantOS PixelSlim

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Tkinter](https://img.shields.io/badge/Tkinter-GUI-2563EB?style=for-the-badge&logo=python&logoColor=white)](https://docs.python.org/3/library/tkinter.html)
[![Pillow](https://img.shields.io/badge/Pillow-Imaging-059669?style=for-the-badge&logo=python&logoColor=white)](https://python-pillow.org/)

A batch image resizer and optimizer built with Python, Tkinter, and Pillow for scaling image folders to exact target dimensions with configurable JPEG/WEBP quality.

![MantOS PixelSlim Preview](screenshots/preview.png)

---

## Why This Project?

Large camera photos and web banners bloat website load times when uploaded at full resolution and uncompressed file size.

* Batch-resizes entire folders (`JPG`, `JPEG`, `PNG`, `WEBP`, `BMP`) to target width/height dimensions with adjustable compression quality (`1`–`100`).
* Saves optimized copies into an output directory while keeping source files untouched.

---

## Features

| Feature | Description | Status |
|---|---|---|
| Batch Dimension Resizing | Resizes all supported images in a directory to specified `Width x Height` pixels. | Complete |
| Quality Compression Control | Applies user-defined JPEG/WEBP compression (`quality` + `optimize=True`) for smaller file sizes. | Complete |
| Non-Destructive Output | Writes resized images to a dedicated output folder and displays total processed count. | Complete |

---

## Tech Stack & Dependencies

| Layer | Technology | Purpose |
|---|---|---|
| Core GUI | Python `tkinter` (`filedialog`, `messagebox`) | Folder pickers, dimension/quality controls, and Help dialog |
| Image Engine | `Pillow` (`Image`, `ImageTk`) | High-quality resizing (`LANCZOS`), format optimization, and app icon |

---

## Project Structure

```text
MantOS PixelSlim/
├── MantOS_PixelSlim.py                    # Application source & entry point
├── LICENSE                                # MIT License
├── README.md                             
├── .gitignore                            
├── assets/
│   └── icons/
│       └── my_icon.ico
├── docs/
│   ├── HOW_TO_USE.txt
│   └── LICENSE.txt
├── MantOS - PixelSlim Setup.exe       # Signed Windows installer
└── screenshots/
    └── preview.png
```

---

## Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com/mantrariziya/PixelSlim.git
   cd PixelSlim
   ```
2. Install required Python packages:
   ```bash
   pip install pillow
   ```
3. Run the application:
   ```bash
   python MantOS_PixelSlim.py
   ```
4. Optional (Windows): Install via `MantOS - PixelSlim Setup.exe` (also available in **Releases**).

---

## Author

Mantra Riziya

[![Portfolio](https://img.shields.io/badge/Portfolio-mantos.in-22D3EE?style=flat&logo=googlechrome&logoColor=white)](https://mantos.in)
[![GitHub](https://img.shields.io/badge/GitHub-mantrariziya-181717?style=flat&logo=github)](https://github.com/mantrariziya)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-mantra--riziya-0A66C2?style=flat&logo=linkedin)](https://linkedin.com/in/mantra-riziya-7aa1752b6)
[![Email](https://img.shields.io/badge/Email-riziyamantra@gmail.com-D14836?style=flat&logo=gmail)](mailto:riziyamantra@gmail.com)

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
