import shutil
import os

scratch_dir = r"C:\Users\Administrator\.gemini\antigravity\brain\17bbc3a9-3aa1-465f-8222-1b0ced5bfe30\scratch"
worktree_dir = r"C:\Users\Administrator\.gemini\antigravity\worktrees\resilient-bardeen\compare_bizno_excel_rows"

copied_count = 0
for root, dirs, files in os.walk(scratch_dir):
    for f in files:
        src = os.path.join(root, f)
        # avoid copying very large files if any, but scratch scripts and jsons are fine
        dst = os.path.join(worktree_dir, f)
        shutil.copy2(src, dst)
        print(f"Copied {f}")
        copied_count += 1

print(f"Total copied from scratch: {copied_count}")
