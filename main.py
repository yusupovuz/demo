GOOGLE_API_KEY = None
with open('.env','rt') as f:
    k = f.readlines()
    t = k[0].split('=')
    if t[0].strip() == 'GOOGLE_API_KEY':
        GOOGLE_API_KEY = t[1]
print(GOOGLE_API_KEY)
#git - version control system
#GitHub, Azure