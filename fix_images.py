import os
import shutil
import re

tex_file = '/Users/varunpatil/Desktop/UIUDP/prototype_15.tex'
screenshots_dir = '/Users/varunpatil/Desktop/SCREENSHOTS'
dest_dir = '/Users/varunpatil/Desktop/UIUDP/prototype_screens'

mapping = {
    '11.34.46': 'scr_1.png',
    '11.35.11': 'scr_2.png',
    '11.36.26': 'scr_3_1.png',
    '11.46.50': 'scr_3_2.png',
    '11.47.06': 'scr_3_3.png',
    '11.36.56': 'scr_4.png',
    '11.37.10': 'scr_5.png',
    '11.37.26': 'scr_6_1.png',
    '11.37.42': 'scr_6_2.png',
    '11.37.56': 'scr_7.png',
    '11.38.06': 'scr_8_1.png',
    '11.38.18': 'scr_8_2.png',
    '11.39.06': 'scr_9.png',
    '11.39.33': 'scr_10.png',
    '11.39.57': 'scr_11.png'
}

with open(tex_file, 'r') as f:
    content = f.read()

# Make the changes that the user wanted: update captions, add \newpage, and replace the \includegraphics calls
user_diff_replacements = [
    (r'\\includegraphics\[width=0.4\\textwidth\]\{01_email_verification.png\}', r'\\includegraphics[width=0.4\\textwidth]{scr_1.png}'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{02_anonymous_setup.png\}\n\\caption\{Anonymous Setup --- Demonstrates "Safe Exploration" and "Deferred Choices" through a regenerable, system-assigned pseudonym without requiring personal photos\.\}\n\\end\{figure\}\n\n\\begin\{figure\}\[H\]\n\\centering\n\\includegraphics\[width=0.4\\textwidth\]\{02b_name_regeneration.png\}\n\\caption\{Name Regeneration --- The interactive "Try a different name" mechanic empowers user control and freedom\.\}\n\\end\{figure\}', r'\\includegraphics[width=0.4\\textwidth]{scr_2.png}\n\\caption{Anonymous Setup --- Demonstrates "Safe Exploration" and "Deferred Choices" through a regenerable, system-assigned pseudonym without requiring personal photos. The interactive "Try a different name" mechanic empowers user control and freedom.}\n\\end{figure}\n\n'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{03_onboarding.png\}', r'\\includegraphics[width=0.4\\textwidth]{scr_3_1.png}'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{03b_language_selection.png\}', r'\\includegraphics[width=0.4\\textwidth]{scr_3_2.png}'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{03c_connection_intent.png\}\n\\caption\{Connection Intent --- Allowing users to set their intent: "Just exploring", "Open to chat", or "Looking to connect", based on their comfort level\.\}\n\\end\{figure\}', r'\\includegraphics[width=0.4\\textwidth]{scr_3_3.png}\n\\caption{Connection Intent --- Allowing users to set their intent: "Just exploring", "Open to chat", or "Looking to connect", based on their comfort level.}\n\\end{figure}\n\\newpage'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{04_discovery.png\}', r'\\includegraphics[width=0.4\\textwidth]{scr_4.png}'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{05_match_found.png\}\n\\caption\{Match Found --- A transient modal overlay delivering "Instant Gratification"\. The symmetrical layout reinforces the visual metaphor of connection\.\}\n\\end\{figure\}', r'\\includegraphics[width=0.4\\textwidth]{scr_5.png}\n\\caption{Match Found --- A transient modal overlay delivering "Instant Gratification". The symmetrical layout reinforces the visual metaphor of connection.}\n\\end{figure}\n\\newpage'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{06a_chat_list.png\}', r'\\includegraphics[width=0.4\\textwidth]{scr_6_1.png}'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{06_chat.png\}', r'\\includegraphics[width=0.4\\textwidth]{scr_6_2.png}'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{07_inactivity.png\}', r'\\includegraphics[width=0.4\\textwidth]{scr_7.png}'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{08a_pods_list.png\}', r'\\includegraphics[width=0.4\\textwidth]{scr_8_1.png}'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{08_pods.png\}\n\\caption\{Pod Chats --- Small-group discussions extending the platform from 1-on-1 interactions to community-level engagement, providing powerful social proof\.\}\n\\end\{figure\}', r'\\includegraphics[width=0.4\\textwidth]{scr_8_2.png}\n\\caption{Pod Chats --- Small-group discussions extending the platform from 1-on-1 interactions to community-level engagement, providing powerful social proof.}\n\\end{figure}\n\\newpage'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{09_trust.png\}', r'\\includegraphics[width=0.4\\textwidth]{scr_9.png}'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{10_offline.png\}', r'\\includegraphics[width=0.4\\textwidth]{scr_10.png}'),
    (r'\\includegraphics\[width=0.4\\textwidth\]\{11_settings_dark_mode.png\}', r'\\includegraphics[width=0.4\\textwidth]{scr_11.png}')
]

for src, dst in user_diff_replacements:
    content = re.sub(src, dst, content)

with open(tex_file, 'w') as f:
    f.write(content)

# Copy the images
for fname in os.listdir(screenshots_dir):
    for time_str, dest_name in mapping.items():
        if time_str in fname:
            src_path = os.path.join(screenshots_dir, fname)
            dst_path = os.path.join(dest_dir, dest_name)
            shutil.copy2(src_path, dst_path)
            print(f"Copied {fname} to {dest_name}")

