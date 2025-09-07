@echo off
set /p userInput=Nhap file ui muon chuyen doi sang bat: 
echo You entered: %userInput%

if not exist "%userInput%.ui" (
	echo File.txt KHONG ton tai!
	pause
	exit /b
) else (
	echo file ton tai
	pyuic5 %userInput%.ui -o %userInput%.py
	echo Doi 1s
	timeout /t 1 /nobreak >nul
	echo Da het 1s
	python WindowAutoClickMain.py
	pause
)