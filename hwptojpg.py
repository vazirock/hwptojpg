"""
HWP/HWPX to JPG Converter
Developer: 설주무관(SScity)
"""

import warnings
warnings.filterwarnings("ignore")

# 콘솔 출력 메시지
print("=" * 50)
print("한글파일(hwp, hwpx)을 PDF와 JPG 파일로 변환해주는 프로그램입니다")
print("=" * 50 + "\n")

import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox
from hwpwings import HWP
from pdf2image import convert_from_path
from PIL import Image


def get_poppler_path():
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, "poppler", "Library", "bin")


def convert_hwp_files(hwp_files, output_folder):
    os.makedirs(output_folder, exist_ok=True)
    poppler_path = get_poppler_path()

    for hwp_path in hwp_files:
        filename = os.path.basename(hwp_path)
        try:
            print(f"변환 중: {filename}")
            name = os.path.splitext(filename)[0]
            doc = HWP()
            doc.hide_window()
            doc.open(hwp_path)

            # 자동 생성된 빈 문서 닫기
            if doc.hwp.XHwpDocuments.Count > 1:
                doc.hwp.XHwpDocuments.Item(1).Close(True)

            # HWP/HWPX → PDF
            pdf_base = os.path.join(output_folder, name)
            pdf_path = pdf_base + ".pdf"
            pdfx_path = pdf_base + ".pdfx"
            doc.to_PDF(pdf_path)
            doc.quit()


            # 실제 저장된 PDF 확장자 확인
            if os.path.exists(pdfx_path):
                pdf_path = pdfx_path

            # PDF → 여러 JPG
            images = convert_from_path(pdf_path, dpi=300, poppler_path=poppler_path)
            jpg_base_path = os.path.join(output_folder, name)

            for idx, image in enumerate(images, start=1):
                output_image_path = f"{jpg_base_path}_page{idx}.jpg"
                image.save(output_image_path, 'JPEG')
                print(f"  저장됨: {output_image_path}")

            print(f"  변환 완료: {filename}\n")

        except Exception as e:
            print(f"  오류 발생: {filename} - {e}")


def main():
    root = tk.Tk()
    root.withdraw()

    # 파일 선택 (다중 선택 가능)
    hwp_files = filedialog.askopenfilenames(
        title="변환할 HWP/HWPX 파일을 선택하세요 (다중 선택 가능)",
        filetypes=[("한글 파일", "*.hwp *.hwpx"), ("모든 파일", "*.*")]
    )

    if not hwp_files:
        messagebox.showinfo("안내", "파일이 선택되지 않았습니다.")
        root.destroy()
        return

    # 저장 폴더 선택
    output_folder = filedialog.askdirectory(title="JPG 파일을 저장할 폴더를 선택하세요")

    if not output_folder:
        messagebox.showinfo("안내", "저장 폴더가 선택되지 않았습니다.")
        root.destroy()
        return

    print(f"선택된 파일: {len(hwp_files)}개")
    print(f"저장 위치: {output_folder}\n")

    convert_hwp_files(hwp_files, output_folder)

    messagebox.showinfo("완료", f"변환이 완료되었습니다!\n저장 위치: {output_folder}")
    os.startfile(output_folder)

    root.destroy()


if __name__ == "__main__":
    main()
