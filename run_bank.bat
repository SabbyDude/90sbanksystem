@echo off
mode con: cols=120 lines=40

title SABBYDOOF CENTRAL BANK
cls
:: Start the command prompt maximized
start /max cmd /c "python bankapp.py"
exit