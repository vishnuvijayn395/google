import zipfile
import xml.etree.ElementTree as ET
import sys

def extract_text_from_pptx(pptx_path, output_path):
    try:
        with zipfile.ZipFile(pptx_path, 'r') as z:
            slides = [f for f in z.namelist() if f.startswith('ppt/slides/slide') and f.endswith('.xml')]
            # Sort slides properly (slide1.xml, slide2.xml, ...)
            slides.sort(key=lambda x: int(''.join(filter(str.isdigit, x.split('/')[-1]))))
            
            with open(output_path, 'w', encoding='utf-8') as f_out:
                for i, slide in enumerate(slides, 1):
                    f_out.write(f"--- Slide {i} ---\n")
                    xml_content = z.read(slide)
                    tree = ET.fromstring(xml_content)
                    ns = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main'}
                    texts = []
                    for p in tree.iterfind('.//a:p', ns):
                        p_text = ""
                        for t in p.iterfind('.//a:t', ns):
                            if t.text:
                                p_text += t.text
                        if p_text.strip():
                            texts.append(p_text)
                    
                    for t in texts:
                        f_out.write(t + "\n")
                    f_out.write("\n")
        print("Extraction complete.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 2:
        extract_text_from_pptx(sys.argv[1], sys.argv[2])
    else:
        print("Usage: python extract_pptx.py <input.pptx> <output.md>")
