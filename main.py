import tkinter as tk
from tkinter import messagebox, scrolledtext
import pyttsx3

def speak_text():
    """Function to speak the text"""
    text = text_area.get("1.0", tk.END).strip()
    
    if not text or text == "Type your message here...":
        messagebox.showwarning("Warning", "Please enter some text!")
        return
    
    try:
        status_label.config(text="🔄 Speaking...", fg="#FF9800")
        root.update()
        
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        
        status_label.config(text="✅ Speech completed!", fg="#4CAF50")
    except Exception as e:
        messagebox.showerror("Error", f"Could not speak text: {str(e)}")
        status_label.config(text="❌ Error occurred", fg="#f44336")

def clear_text():
    """Clear the text area"""
    text_area.delete("1.0", tk.END)
    text_area.insert("1.0", "Type your message here...")
    text_area.config(fg="#999999")
    status_label.config(text="🗑️ Text cleared", fg="#9C27B0")

def on_text_click(event):
    """Handle text area click event"""
    if text_area.get("1.0", tk.END).strip() == "Type your message here...":
        text_area.delete("1.0", tk.END)
        text_area.config(fg="#000000")

def on_text_focus_out(event):
    """Handle text area focus out event"""
    if not text_area.get("1.0", tk.END).strip():
        text_area.insert("1.0", "Type your message here...")
        text_area.config(fg="#999999")

           # Button hover effects
def on_enter_speak(e):
    speak_button.config(bg="#45a049", relief="raised", bd=2)

def on_leave_speak(e):
    speak_button.config(bg="#4CAF50", relief="flat", bd=0)

def on_enter_clear(e):
    clear_button.config(bg="#d32f2f", relief="raised", bd=2)

def on_leave_clear(e):
    clear_button.config(bg="#f44336", relief="flat", bd=0)

           # Create main window
root = tk.Tk()
root.title("🎤 Chatterly - Text to Speech")
root.geometry("650x550")
root.configure(bg="#f8f9fa")
root.resizable(True, True)

          # Main container with padding
main_frame = tk.Frame(root, bg="#f8f9fa")
main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)

                # Header section
header_frame = tk.Frame(main_frame, bg="#f8f9fa")
header_frame.pack(fill=tk.X, pady=(0, 30))

          # Title with modern styling
title_label = tk.Label(header_frame, text="🎤 Chatterly", 
                      font=("Segoe UI", 28, "bold"), 
                      fg="#2196F3", bg="#f8f9fa")
title_label.pack()

                  # Subtitle
subtitle_label = tk.Label(header_frame, text="Transform your text into speech", 
                         font=("Segoe UI", 12), 
                         fg="#666666", bg="#f8f9fa")
subtitle_label.pack(pady=(5, 0))

                    # Text input section
text_frame = tk.Frame(main_frame, bg="#f8f9fa")
text_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 25))

                 # Text area label
text_label = tk.Label(text_frame, text="✍️ Enter your text:", 
                     font=("Segoe UI", 14, "bold"), 
                     fg="#333333", bg="#f8f9fa")
text_label.pack(anchor="w", pady=(0, 10))

                 # Enhanced text area with modern styling
text_area = scrolledtext.ScrolledText(text_frame, wrap=tk.WORD, 
                                     width=60, height=12,
                                     font=("Segoe UI", 12),
                                     bg="#ffffff",
                                     fg="#999999",
                                     relief="solid",
                                     bd=1,
                                     selectbackground="#e3f2fd",
                                     insertbackground="#2196F3",
                                     padx=15, pady=15)
text_area.pack(fill=tk.BOTH, expand=True)

                       # Add placeholder text
text_area.insert("1.0", "Type your message here...")

                 # Bind events for placeholder functionality
text_area.bind("<FocusIn>", on_text_click)
text_area.bind("<FocusOut>", on_text_focus_out)

                 # Button section with enhanced styling
button_frame = tk.Frame(main_frame, bg="#f8f9fa")
button_frame.pack(fill=tk.X, pady=(0, 20))

            # Create a centered frame for buttons
button_center_frame = tk.Frame(button_frame, bg="#f8f9fa")
button_center_frame.pack()

            # Modern Speak button with larger size and better styling
speak_button = tk.Button(button_center_frame, 
                        text="🔊  SPEAK TEXT",
                        command=speak_text,
                        font=("Segoe UI", 14, "bold"),
                        bg="#4CAF50",
                        fg="white",
                        activebackground="#45a049",
                        activeforeground="white",
                        relief="flat",
                        bd=0,
                        padx=40,
                        pady=15,
                        cursor="hand2")
speak_button.pack(side=tk.LEFT, padx=15)

             # Modern Clear button with larger size
clear_button = tk.Button(button_center_frame,
                        text="🗑️  CLEAR TEXT",
                        command=clear_text,
                        font=("Segoe UI", 14, "bold"),
                        bg="#f44336",
                        fg="white",
                        activebackground="#d32f2f",
                        activeforeground="white",
                        relief="flat",
                        bd=0,
                        padx=40,
                        pady=15,
                        cursor="hand2")
clear_button.pack(side=tk.LEFT, padx=15)

             # Bind hover effects
speak_button.bind("<Enter>", on_enter_speak)
speak_button.bind("<Leave>", on_leave_speak)
clear_button.bind("<Enter>", on_enter_clear)
clear_button.bind("<Leave>", on_leave_clear)

           # Enhanced status section
status_frame = tk.Frame(main_frame, bg="#f8f9fa")
status_frame.pack(fill=tk.X)

             # Status indicator with modern styling
status_label = tk.Label(status_frame, 
                       text="🟢 Ready to speak", 
                       font=("Segoe UI", 11, "bold"), 
                       fg="#4CAF50", 
                       bg="#f8f9fa")
status_label.pack()

        # Footer with version info
footer_label = tk.Label(status_frame, 
                       text="Powered by pyttsx3 • Version 1.0", 
                       font=("Segoe UI", 9), 
                       fg="#999999", 
                       bg="#f8f9fa")
footer_label.pack(pady=(10, 0))

          # Center window on screen with improved positioning
root.update_idletasks()
window_width = root.winfo_width()
window_height = root.winfo_height()
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

          # Calculate position for center
x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2 - 50  # Slightly higher than center

root.geometry(f"{window_width}x{window_height}+{x}+{y}")

          # Set minimum window size and make sure it's properly sized
root.minsize(600, 500)

           # Force the window to show at the specified size
root.geometry("700x600")

print("🎤 Starting Chatterly with enhanced GUI...")
if __name__ == "__main__":
    try:
        root.mainloop()
    except KeyboardInterrupt:
        print("\n👋 Chatterly closed by user.")
    except Exception as e:
        print(f"❌ Error: {e}")