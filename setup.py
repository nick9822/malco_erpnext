# -*- coding: utf-8 -*-
from setuptools import setup, find_packages
import re, ast

# get version from __version__ variable in malco_erpnext/__init__.py
_version_re = re.compile(r'__version__\s+=\s+(.*)')

with open('malco_erpnext/__init__.py', 'rb') as f:
    version = str(ast.literal_eval(_version_re.search(
        f.read().decode('utf-8')).group(1)))

with open("requirements.txt", encoding="utf-8") as f:
	install_requires = [line.strip() for line in f if line.strip() and not line.startswith("#")]

setup(
	name='malco_erpnext',
	version=version,
	description='Malco ERPNext Extension',
	author='GoElite',
	author_email='contact@goelite.in',
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires,
)
