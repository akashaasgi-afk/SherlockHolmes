set -e
unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS
B=/opt/asdk/build-tools/35.0.0;J=/opt/asdk/platforms/android-35/android.jar;S=app/src/main;rm -rf out;mkdir -p out/c out/g
$B/aapt2 compile --dir $S/res -o out/r.zip;$B/aapt2 link -o out/a.apk -I $J --manifest $S/AndroidManifest.xml --java out/g out/r.zip --auto-add-overlay
javac -encoding UTF-8 -nowarn -Xlint:-options -source 11 -target 11 -classpath $J -d out/c $(find $S/java out/g -name '*.java') 2>&1 | grep -v "^Note" || true
$B/d8 --release --lib $J --min-api 26 --output out $(find out/c -name '*.class');cd out;zip -q -j a.apk classes.dex;$B/zipalign -f -p 4 a.apk b.apk
KP=$(cat ../key/pass);$B/apksigner sign --ks ../key/gaia.p12 --ks-pass pass:$KP --out GaiaSpeak.apk b.apk;$B/apksigner verify --verbose GaiaSpeak.apk | head -4;ls -l GaiaSpeak.apk
