"""
Created 09. Dezember 2025 by Daniel Van Opdenbosch, Technical University of Munich

This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. It is distributed without any warranty or implied warranty of merchantability or fitness for a particular purpose. See the GNU general public license for more details: <http://www.gnu.org/licenses/>
"""

import os
import glob
import numpy as np
import matplotlib.pyplot as plt
from scipy import interpolate

for f in glob.glob('*.csv'):
	filename=os.path.splitext(f)[0]
	plt.close('all')

	if 'RSM' in open(f).readlines()[0]:
		deltaphi_deg,ttchi_deg,yobs=np.genfromtxt(f,delimiter=',',unpack=True,skip_header=2)
		Y,X=np.meshgrid(np.unique(2*np.sin(np.radians(ttchi_deg/2))/1.5406),np.unique(deltaphi_deg))
	else:
		psi_deg,phi_deg,yobs=np.genfromtxt(f,delimiter=',',unpack=True)
		psi_deg,phi_deg=np.nan_to_num(psi_deg),np.nan_to_num(phi_deg)
		X,Y=np.meshgrid(np.radians(np.unique(phi_deg)),np.unique(psi_deg))
		plt.subplot(projection='polar')

	plt.contourf(X,Y,np.reshape(yobs,X.shape),cmap='coolwarm')

	plt.tight_layout(pad=0.1)
	plt.savefig(filename+'.pdf')
	plt.savefig(filename+'.png')
