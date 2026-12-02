import sys
import xml.etree.ElementTree as ET
#import time
import sys
import os
from PyQt5 import uic
from PyQt5.QtWidgets import *
from PyQt5.QtGui import QFont
import subprocess
class Goyda(QMainWindow):
	def __init__(self):
		super().__init__()
		uic.loadUi('baza.ui', self)
		self.pushButton.clicked.connect(self.cond)
		self.pushButton_2.clicked.connect(self.ffplay)
		self.pushButton_3.clicked.connect(self.mpv)
		self.action.triggered.connect(self.about)
		self.action_3.triggered.connect(sys.exit)
	def ffplay(self):
		if self.checkBox_2.isChecked():
			potok = self.lineEdit_2.text()
		else:
			potok = 'rtsp://'+str(self.lineEdit.text())+':554'
		if self.checkBox.isChecked():
			cmd = ['torsocks','ffplay','-rtsp_transport','tcp',potok]
		else:
			cmd = ['ffplay',potok]
		self.doWork(True)
		try:
			subprocess.run(cmd)
		except Exception as err:
			QMessageBox.critical(self,'Ошибка',err)
		self.doWork(False)
	def mpv(self):
		if self.checkBox_2.isChecked():
			potok = self.lineEdit_2.text()
		else:
			potok = 'rtsp://'+str(self.lineEdit.text())+':554'
		if self.checkBox.isChecked():
			#print(potok)
			cmd = ['torsocks','mpv',potok]
		else:
			cmd = ['mpv',potok]
		self.doWork(True)
		subprocess.run(cmd)
		self.doWork(False)
	def cond(self):
		self.doWork(True)
		#print('ПОМЕНЯТЬ')
		#time.sleep(100)
		host_to_pass = self.lineEdit.text() # Что было в той строке
		ports = self.nmap(host_to_pass) # получиьт порты
		if ports != "НЕТ": # т. е. если в ф. nmap ничего не сдохло
			self.textBrowser.setText('')
			for port in ports:
				self.textBrowser.append(port) #В список портов в гуишке
			if '554' in ports: # 554 - порт RTSP. Если есть - надпись зелёная, иначе - красная
				self.is_rtsp_label.setText('ДА')
				self.is_rtsp_label.setStyleSheet('color: green')
			else:
				self.is_rtsp_label.setText('НЕТ')
				self.is_rtsp_label.setStyleSheet('color: red') # Можно так, можно #FFFF; type shit
		#self.label_6.setText('Простаиваем')
		#self.label_6.setStyleSheet("color: black")
		self.doWork(False)
				
	def nmap(self,host):
		#if self.checkBox.isChecked(): # Чек если поставили галочку torsocks ------- не работает нихера
			#cmd = ['torsocks','nmap','-oX','-',host]
		#else:
		cmd = ['nmap','-oX','-',host]
		try:
			ports = []
			result = subprocess.run(cmd, capture_output=True, text=True, check=True)
			root = ET.fromstring(result.stdout)
			for host in root.findall('host'): # Найти корень xmlки
				if host.find('status').get('state') == 'up': #Если хост вообще отвечает
					for p in host.findall('./ports/port'): # Найти все порты, которые нашёл nmap
						if p.find('state').get('state') == 'open': # Если открытый
							ports.append(p.get('portid')) # Номер порта добаить в список
		except Exception as vykid:
			QMessageBox.critical(self,'Ошибка',str(vykid)+'('+str(cmd)+')') # Если что-то не так - кидает ошибку и передаёт "НЕТ" как результат
			ports = "НЕТ"
		return ports
	def doWork(self,isTr):
		#print(isTr)
		if isTr == True:
			self.label_6.setText('Работаем!')
			self.label_6.setStyleSheet("color: red")
		else:
			self.label_6.setText('Простаиваем')
			self.label_6.setStyleSheet("color: black")
		QApplication.processEvents() # <--- субпроцесс почему-то не даёт куте обновлять окно|, пока работает, поэтому надо обновить окно до того, как он зщаработает, и это надо телать так и никак иначе. TIME НЕ ПОМОЖЕТ!
	def about(self):
		QMessageBox.about(self,'О программе',"  Nekto's own ffmpeg wrapper\nПрограмма для теста камер, потоков и прочего\n  2026 nekto-n")
		
app = QApplication(sys.argv)
ex = Goyda()
ex.show()
sys.exit(app.exec_())
