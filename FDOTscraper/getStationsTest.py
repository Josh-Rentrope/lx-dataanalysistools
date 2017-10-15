from __future__ import print_function
from os.path import join, dirname, abspath
import xlrd, xlwt, os, sys
from html.parser import HTMLParser
#http://www3.dot.state.fl.us/trafficinformation/
class FLDeviceHTMLParser(HTMLParser):
	def handle_starttag(self, tag, attrs):
		
		for name, value in attrs:
			if name == 'href' and value[0:10]=="javascript":
				tupleV = eval(value[28:])
				self.devices.append([int(tupleV[0]),tupleV[1]])
		
			

	def handle_endtag(self, tag):
		pass

	def handle_data(self, data):
		pass
	
	devices = []
	
htmlData = open("devices.html").read()
parser = FLDeviceHTMLParser()
parser.feed(htmlData)
print(parser.devices)