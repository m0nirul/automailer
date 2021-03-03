# setup.py

from setuptools import setup, find_packages

setup(
	name='automailer',
	version='0.1',
	packages=find_packages(),
	install_requires=[
		'python-dotenv',
		'jinja2',
		'schedule',
	],
	entry_points={
		'console_scripts': [
			'automailer=automailer.main:main',
		],
	},
)