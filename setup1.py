import os
import re

# Folder jahan HTML files hain
folder_path = r"C:\Users\Gadri\Desktop\YourProject"

# Naya footer
new_footer = '''
</div><br><br>
<p class="rights-text">Copyright © 2025 Created By Akash Pal, All Rights Reserved.</p>
<br><p><img src="images/icon/location.png"> Amity University Noida<br>Noida, Sec.125, Uttar Pradesh</p><br>
<p><img src="images/icon/phone.png"> +91 9628690962<br><img src="images/icon/mail.png">&nbsp; akashgadriya3@gmail.com</p>
</div>
'''

# Function to replace footer in HTML files
def update_footer(folder):
    for root, dirs, files in os.walk(folder):
        for file in files:
            if file.endswith(".html"):
                file_path = os.path.join(root, file)
                
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                
                # Regular expression to find old footer
                footer_pattern = re.compile(
                    r'</div><br><br>.*?Created By.*?</div>',
                    re.DOTALL
                )
                
                # Replace old footer with new footer
                if footer_pattern.search(content):
                    content = footer_pattern.sub(new_footer, content)
                    with open(file_path, "w", encoding="utf-8") as f:
                        f.write(content)
                    print(f"Footer updated in {file_path}")
                else:
                    # Agar footer nahi mila, to </body> ke pehle add kare
                    if "</body>" in content:
                        content = content.replace("</body>", new_footer + "\n</body>")
                        with open(file_path, "w", encoding="utf-8") as f:
                            f.write(content)
                        print(f"Footer added to {file_path}")
                    else:
                        print(f"No suitable place found in {file_path}")

# Run
update_footer(folder_path)
