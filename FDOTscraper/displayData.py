import matplotlib.pyplot as plt
import sys
from os.path import join, dirname, abspath
import xlrd

xvals = []
yvals = [i for i in range(24)]

file_name = "FLStation0130.xls"
try:
	file_name = sys.argv[1]
	print("Using File: " + file_name)
except:
	print("Using Default FLStation0130.xls")
	
# Open the workbook
xl_workbook = xlrd.open_workbook(file_name)

xl_sheet = xl_workbook.sheet_by_index(0)
for i in range(3,26):
	#print(xl_sheet.cell(i,0),xl_sheet.cell(i,1),xl_sheet.cell(i,2),xl_sheet.cell(i,3))
	xvals.append(int(xl_sheet.cell(i,2).value));

plt.plot(xvals)

plt.axis([0, 23, min(xvals), max(xvals)])
plt.ylabel('Volume of Traffic')
plt.show()