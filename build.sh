#!/bin/bash
# Fabrique Nora.apk (Ubuntu : apt install aapt apksigner zipalign dalvik-exchange libandroid-23-java openjdk-21-jdk)
: "${NORA_CLE:?mets le mot de passe de la clé dans NORA_CLE}"; set -e; cd "$(dirname "$0")"; J=/usr/lib/android-sdk/platforms/android-23/android.jar
rm -rf out; mkdir -p out/c
[ -f nora.keystore ] || keytool -genkeypair -keystore nora.keystore -storepass "$NORA_CLE" -alias nora -keyalg RSA -keysize 3072 -validity 10000 -dname "CN=math_0235" 2>/dev/null
javac -nowarn -encoding UTF-8 -source 8 -target 8 -bootclasspath $J -d out/c src/be/math0235/nora/*.java
aapt package -f -M AndroidManifest.xml -S res -A assets -I $J -F out/u.apk
dalvik-exchange --dex --min-sdk-version=24 --output=out/classes.dex out/c
mkdir -p out/lib && cp -r lib/arm64-v8a out/lib/
(cd out && aapt add u.apk classes.dex lib/arm64-v8a/*.so >/dev/null)
zipalign -f -p 4 out/u.apk out/a.apk
apksigner sign --ks nora.keystore --ks-pass env:NORA_CLE --out Nora.apk out/a.apk
# module « Nora Messages »
(cd plugin; rm -rf ../out/p; mkdir -p ../out/p/c; javac -nowarn -encoding UTF-8 -source 8 -target 8 -bootclasspath $J -d ../out/p/c src/be/math0235/nora/messages/*.java
aapt package -f -M AndroidManifest.xml -S res -I $J -F ../out/p/u.apk; dalvik-exchange --dex --min-sdk-version=24 --output=../out/p/classes.dex ../out/p/c)
(cd out/p && aapt add u.apk classes.dex >/dev/null); zipalign -f 4 out/p/u.apk out/p/a.apk; mkdir -p dist
apksigner sign --ks nora.keystore --ks-pass env:NORA_CLE --out dist/Nora-Messages.apk out/p/a.apk; rm -f dist/*.idsig
# module « Nora Mains »
(cd mains; mkdir -p ../out/m/c; javac -nowarn -encoding UTF-8 -source 8 -target 8 -bootclasspath $J -d ../out/m/c src/be/math0235/nora/mains/*.java
aapt package -f -M AndroidManifest.xml -S res -I $J -F ../out/m/u.apk; dalvik-exchange --dex --min-sdk-version=24 --output=../out/m/classes.dex ../out/m/c)
(cd out/m && aapt add u.apk classes.dex >/dev/null); zipalign -f 4 out/m/u.apk out/m/a.apk
apksigner sign --ks nora.keystore --ks-pass env:NORA_CLE --out dist/Nora-Mains.apk out/m/a.apk; rm -f dist/*.idsig
cp Nora.apk dist/; cp pc/Nora.pyw dist/
python3 - <<'P'
import hashlib,json,re
m=open('AndroidManifest.xml').read(); h=lambda f:hashlib.sha256(open('dist/'+f,'rb').read()).hexdigest()
c,n=re.search(r'versionCode="(\d+)" android:versionName="([^"]+)"',m).groups()
assert 'CODE, NAME = %s, "%s"'%(c,n) in open('pc/Nora.pyw').read(), 'version différente entre PC et téléphone'
json.dump({'code':int(c),'name':n,'apkSha':h('Nora.apk'),'pcSha':h('Nora.pyw'),'msgSha':h('Nora-Messages.apk'),'handSha':h('Nora-Mains.apk')},open('dist/version.json','w'))
P
