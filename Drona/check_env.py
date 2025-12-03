import sys, importlib.util
print('sys.executable=' + sys.executable)
print('python_version=' + sys.version.split()[0])
print('pip_present=' + str(bool(importlib.util.find_spec('pip'))))
print('ensurepip_present=' + str(bool(importlib.util.find_spec('ensurepip'))))
print('site_packages:')
try:
    import site
    print('\n'.join(site.getsitepackages()))
except Exception as e:
    print('could not get site packages:', e)
