Set WshShell = CreateObject("WScript.Shell")
WshShell.Run "cmd /c cd /d ""c:\Users\moham\OneDrive\Desktop\a114 03"" && python manage.py runserver 0.0.0.0:8000", 0, False
