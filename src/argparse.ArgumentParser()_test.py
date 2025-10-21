import argparse

VERSION	=	'2025.10.20'

def get_args( input=None, LocResVersion=None, output=None ):
	# Construct arguments dynamically
	parser = argparse.ArgumentParser(
		add_help=True,
		description=
		f'''
		LocRes-Builder v{VERSION}
		Decrypts & Encrypts Unreal Engine's Localization Resource ( .locmeta & .locres ) files
		\033[34mhttps://github.com/KodywithaK/LocRes-Builder\033[00m

		LocRes Builder ver 0.1.2 by matyalatte
		\033[34mhttps://github.com/matyalatte/LocRes-Builder\033[00m
		''',
		formatter_class=argparse.RawTextHelpFormatter,
		epilog='''------------------------------------------------------------------------------------------------------------------------------------------------------'''
	)
	parser.add_argument('-i','--input',			required=True,	type=str,						metavar='"path/to/input"',	help=f'\033[33mDECRYPTING\033[00m:\n\t\tpath/to/input/Game.locmeta\n\033[32mENCRYPTING\033[00m:\n\t\tpath/to/input/locmeta.csv\n\t\tpath/to/input/locmeta.json\n\n')
	parser.add_argument('-v','--LocResVersion',	required=False,	type=int,	choices=[-1,2,3],								help=f'-1	=	auto\n 2	=	Optimized_CRC32,\n 3	=	Optimized_CityHash64_UTF16,\n\033[34mhttps://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Core/FTextLocalizationResourceVersion/ELocResVersion\033[00m\n\n') # Kwk, user defined {LocResVersion}
	parser.add_argument('-o','--output',		required=False,	type=str,						metavar='"path/to/output"',	help=f'\033[33mDECRYPTING\033[00m:\n\t\tpath/to/output/Game/locmeta.csv\n\t\tpath/to/output/Game/{{LANGUAGE}}.csv\n\n\t\tpath/to/output/Game/locmeta.json\n\t\tpath/to/output/Game/{{LANGUAGE}}.json\n\033[32mENCRYPTING\033[00m:\n\t\tpath/to/output/Game/Game.locmeta\n\t\tpath/to/output/Game/{{LANGUAGE}}/Game.locres\n\n')
	args = parser.parse_args()
	return args

if __name__ == '__main__':
	args			=	get_args()			#; print(f'args		=	{args}')
	input			=	args.input			; print(f'input		=	{input}')
	LocResVersion	=	args.LocResVersion	; print(f'LocResVersion	=	{LocResVersion}')
	output			=	args.output			; print(f'output		=	{output}')

	if args.LocResVersion	== -1:
		print(f'\nLocResVerion	=	auto')
	elif args.LocResVersion	== 2:
		print(f'\nLocResVerion	=	Optimized_CRC32')
	elif args.LocResVersion	== 3:
		print(f'\nLocResVerion	=	Optimized_CityHash64_UTF16')
	else:
		print(f'\nLocResVerion	=	{LocResVersion}')

#####################################################################################################
## main.py
#
#KwK(file,LocResVersion,out_dir) # KwK, test
#####################################################################################################
## locres.py
#
#class KwK: # KwK, test
#	input			= None
#	LocResVersion	= None
#	output			= None
#
#	def __init__(self, input, LocResVersion=None, output=None):
#		self.input			=	input			;	print( f'\033[31mKwK.__init__.self.input		=	{self.input}\033[00m' )
#		self.LocResVersion	=	LocResVersion	;	print( f'\033[33mKwK.__init__.self.LocResVersion	=	{self.LocResVersion}\033[00m' )
#		self.output			=	output			;	print( f'\033[32mKwK.__init__.self.output	=	{self.output}\033[00m' )
#		KwK.input			=	input
#		KwK.LocResVersion	=	LocResVersion
#		KwK.output			=	output
#####################################################################################################