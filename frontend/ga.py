import glob
ID = "GTM-5X74NG59"
TAG = f"""<script async src="https://www.googletagmanager.com/gtag/js?id={ID}"></script><script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}
gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',
region:['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH']}});
gtag('js',new Date());gtag('config','{ID}');</script>"""
for f in glob.glob('site/**/index.html', recursive=True):
    h = open(f, encoding='utf-8').read()
    if ID not in h:
        h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + TAG, 1)
        open(f, 'w', encoding='utf-8').write(h)
