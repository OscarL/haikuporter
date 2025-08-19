import os
import pickle


# Port.py's Port objects will populate this as a dict with key/values as follows:
# - '' as keys
# - values will either be a (dict, list) tuple ("(recipeKeysByExtension, definedPhases)")
#   or a dict('exception': string) if the recipe failed to be parsed.
gRecipesCache = None 


def load_from_pickle(path, filename):
	_filename = os.path.join(path, filename)
	if os.path.exists(_filename):
		with open(_filename, 'rb') as f:
			try:
				return pickle.load(f)
			except PickleError as e:
				print('Error loading "%s": "%s"' % (_filename, e))
	else:
		print('INFO. Recipes cache file "%s" not found.' % (_filename, e))

	return dict()


def save_to_pickle(data, path, filename):
	if not data:
		return
	_filename = os.path.join(path, filename)
	with open(_filename, 'wb') as f:
		pickle.dump(data, f)
