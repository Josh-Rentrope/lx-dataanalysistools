from __future__ import print_function
from os.path import join, dirname, abspath
import xlrd, xlwt, os, sys
from html.parser import HTMLParser

# create a subclass and override the handler methods
class MyHTMLParser(HTMLParser):
	def handle_starttag(self, tag, attrs):
		#print(tag)
		if(tag == "font"):
			self.enFont = True
		if(tag == "table"):
			self.enTable = True

	def handle_endtag(self, tag):
		if(tag == "table"):
			self.enTable = False
			self.table+=1
		if(tag == "font"):
			self.enFont = False
		if(tag == "tr"):
			self.adjustCol = 0;
			if(self.adjustRow > 5 and self.rowData != []):
				self.data.append(self.rowData)
				self.rowData = []
			self.adjustRow += 1;

	def handle_data(self, data):
		if(self.table>1 and self.enFont and not self.enTable and self.adjustRow>5):
			self.rowData.append(data.split('\n')[0])
		self.adjustCol += 1

	table = 0
	adjustCol = 0
	adjustRow = 0
	enFont = False
	enTable = False
	rowData = []
	data = []
	

#definitions of semantic data
dayArray = ["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]
monthArray = ["January","February","March","April","May","June","July","August","September","October","November","December"]
timeArray = [str(x%24)+"-"+str((x+1)%24) for x in range(24)]
direction = "East"
#print (timeArray)
#county=75
#station = "0130"
#if len(sys.argv) == 3:
#	county = int(sys.argv[1])
#	station = sys.argv[2]

state = "FL"

class FLDeviceHTMLParser(HTMLParser):
	def handle_starttag(self, tag, attrs):
		
		for name, value in attrs:
			if name == 'href' and value[0:10]=="javascript":
				tupleV = eval(value[28:])
				self.devices.append([tupleV[0],tupleV[1]])
		
			

	def handle_endtag(self, tag):
		pass

	def handle_data(self, data):
		pass
	
	devices = []
	
htmlData = open("devices.html").read()
deviceParser = FLDeviceHTMLParser()
deviceParser.feed(htmlData)
print(deviceParser.devices)
for device in deviceParser.devices[0:0]:
	county= device[0]
	station = device[1]
	#print(device)	
	
	workbook = xlwt.Workbook()
	for month in range(len(monthArray)):
		sheet = workbook.add_sheet(monthArray[month])
		row = 0;
		sheet.write(row, 0, monthArray[month])
		sheet.write(row, 1, direction)
		sheet.write(row, 3, "Station" + str(station))
		row +=1
		sheet.write(row, 0, "Day")
		sheet.write(row, 1, "Time")
		sheet.write(row, 2, "Direction")
		sheet.write(row, 3, "ContraDirection")
		row +=1
		for day in range(len(dayArray)):
			curlCommand= """curl -d "DayDropDown="""+str(day)+"""&MonthDropDown="""+str(month)+"""&CountyID="""+str(county)+"""&StationID="""+station+"""&SubmitButton=Submit&ButtonPressed=Submit&Title&Date1&Time1&TotalHours&Direction\" -H "Content-Type: application/x-www-form-urlencoded" -X POST http://www3.dot.state.fl.us/trafficinformation/CounterData.asp"""
			print(curlCommand)
			htmlData = None
			htmlData = os.popen(curlCommand).read()
			parser = MyHTMLParser()
			parser.data = []
			parser.feed(htmlData)
			for i in range(len(timeArray)):
				sheet.write(row, 0, dayArray[day])
				sheet.write(row, 1, timeArray[i])
				sheet.write(row, 2, parser.data[i][-2])
				sheet.write(row, 3, parser.data[i][-1])
				#sheet.write(row, 3, parser.data[i][2])
				row+=1
	workbook.save('data/'+state+'Station'+str(station)+'.xls')


#xl_workbook = xlrd.open_workbook(fname)
#xl_book= xlrd.open_workbook("data")