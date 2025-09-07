from WindowAutoClick import *
from PyQt5 import uic
import os

class MyMainWindow(QtWidgets.QMainWindow):
    fileUi = ""
    def __init__(self):
        super().__init__()
    
    def loadUi(self):
        print("load ui done")
        name = input("Thuc hien nhap lai ten file can convert to py:")
        nameUi = name + ".ui"
        if(os.path.isfile(nameUi)):
            print("file ton tai")
            uic.loadUi(nameUi, self)
        else:
            print("file ban nhap khong ton tai")
        
        

def main():
    print("start main")
    app = QtWidgets.QApplication([])
    window = MyMainWindow()
    window.loadUi()
    
    window.show()
    app.exec_()
    
if __name__ == "__main__":
    main()
    