import os, argparse, shutil
from locres import LocalizationResources
from locres import KwK # KwK, test
from io_util import compare, get_ext

VERSION	=	'2026.12.28'
SUPPORTED_FORMAT = ['json', 'csv']

def get_args():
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
		epilog='''-----------------------------------------------------------------------------------------------------------------------------------------------------'''
	)
	parser.add_argument('-f',	'--format',			default = 'json',			metavar='{csv,json}',				help='json or csv')
	parser.add_argument('-i',	'--input',			required=True,				metavar='"path/to/input_dir/file"',	help=f'\033[33mDECRYPTING\033[00m:\n\t\tpath/to/input_dir/Game.locmeta\n\033[32mENCRYPTING\033[00m:\n\t\tpath/to/input_dir/locmeta.csv\n\t\tpath/to/input_dir/locmeta.json\n\n')
	parser.add_argument('-o',	'--out_dir',		default = '',				metavar='"path/to/output_dir"',		help=f'\033[33mDECRYPTING\033[00m:\n\t\tpath/to/output_dir/Game/locmeta.csv\n\t\tpath/to/output_dir/Game/{{LANGUAGE}}.csv\n\n\t\tpath/to/output_dir/Game/locmeta.json\n\t\tpath/to/output_dir/Game/{{LANGUAGE}}.json\n\033[32mENCRYPTING\033[00m:\n\t\tpath/to/output_dir/Game/Game.locmeta\n\t\tpath/to/output_dir/Game/{{LANGUAGE}}/Game.locres\n\n')
	parser.add_argument('-v',	'--LocResVersion',	required=False,				type=int,		choices=[2,3],		help=f'2	=	Optimized_CRC32,\n3	=	Optimized_CityHash64_UTF16,\n\033[34mhttps://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Core/FTextLocalizationResourceVersion/ELocResVersion\033[00m\n\n') # KwK, user defined {LocResVersion}
	# parser.add_argument('-v',	'--LocResVersion',	required=False,				type=int,		choices=[-1,2,3],	help=f'-1	=	auto\n2	=	Optimized_CRC32,\n3	=	Optimized_CityHash64_UTF16,\n\033[34mhttps://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Core/FTextLocalizationResourceVersion/ELocResVersion\033[00m\n\n') # KwK, user defined {LocResVersion}
	parser.add_argument('--test',					action='store_true',		help='Check if the script can reconstruct locres files or not.')
	args = parser.parse_args()
	return args

if __name__ == '__main__':
	# matyalatte, print('LocRes Builder ver{} by matyalatte'.format(VERSION))
	args = get_args()
	input = args.input
	LocResVersion		=	args.LocResVersion	#;	print( f'\033[32mLocResVersion	=	{LocResVersion}\033[00m' ) # KwK, user defined {LocResVersion}
	fmt = args.format
	if fmt not in SUPPORTED_FORMAT:
		raise RuntimeError('Unsupported format. ({})'.format(fmt))

	ext = get_ext(input)
	if args.test:
		if ext!='locmeta':
			raise RuntimeError('Specify a .locmeta file.')
		for fmt in SUPPORTED_FORMAT:
			out_dir = '__temp__'
			if os.path.exists(out_dir):
				shutil.rmtree(out_dir)
			# KwK( input, LocResVersion, out_dir ) # KwK, test
			locres = LocalizationResources.load(input)
			text_path = locres.save_as_text(out_dir, fmt=fmt)
			new_locres = LocalizationResources.load_from_text(text_path, fmt=fmt)
			meta_path = new_locres.save(out_dir)
			compare(os.path.dirname(meta_path), os.path.dirname(input), ext=['locres', 'locmeta'], rec=2)
			shutil.rmtree(out_dir)
	else:
		out_dir = args.out_dir
		if ext=='locmeta':
			locres = LocalizationResources.load(input)
			json_path = locres.save_as_text(out_dir, fmt=fmt)
		elif ext in SUPPORTED_FORMAT:
			KwK( input, LocResVersion, out_dir ) # KwK, test
			locres = LocalizationResources.load_from_text(input, fmt=ext)
			meta_path = locres.save(out_dir)
		else:
			raise RuntimeError('Unsupported extension detected. Use locmeta, json, or csv. ({})'.format(ext))
	nones = [lang for res, lang in zip(locres.resources, locres.langs) if res is None]
	if len(nones)==0:
		print('\033[32mDone!\033[00m')
	elif len(nones)==1:
		print('Warning: A resource file for {} not found.'.format(nones[0]))
	else:
		langs = '{}'.format(nones).replace("'", '')[1:-1]
		print('Warning: Some resource files for local languages not found. ({})'.format(langs))
