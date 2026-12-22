%define _unpackaged_files_terminate_build 1

Name: axmlprinter2
Version: 20081010
Release: alt1

Summary: Android binary XML parser and printer
License: Apache-2.0
Group: Development/Java
URL: https://code.google.com/archive/p/android4me/
Source: %name-%version.tar
Source1: https://www.apache.org/licenses/LICENSE-2.0.txt#/LICENSE-Apache-2.0.txt
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: rpm-build-java-osgi
BuildRequires: mvn(xmlpull:xmlpull)
BuildRequires: /usr/bin/xmllint

%description
AXMLPrinter2 reads Android binary XML documents and prints textual XML.
The JAR also provides the Android binary XML parser API for Java tools.

%package javadoc
Summary: API documentation for %name
Group: Development/Documentation

%description javadoc
API documentation for the Android binary XML parser.

%prep
%setup
cp -p %SOURCE1 LICENSE-Apache-2.0.txt

%build
# Use the system XML Pull API in place of the copy in the source archive.
find src/android src/test -type f -name '*.java' | LC_ALL=C sort > sources.list
mkdir classes
javac --release 8 -encoding UTF-8 -cp "%_javadir/xmlpull/xmlpull.jar" \
    -d classes @sources.list
cat > manifest.mf <<'MANIFEST'
Main-Class: test.AXMLPrinter
Class-Path: xmlpull/xmlpull.jar
Bundle-ManifestVersion: 2
Bundle-SymbolicName: android4me.axmlprinter2
Bundle-Version: %version.0.0
Export-Package: android.content.res,android.util
Import-Package: org.xmlpull.v1
Require-Bundle: org.xmlpull.v1
MANIFEST
jar --create --file AXMLPrinter2.jar --manifest manifest.mf -C classes .
javadoc -quiet -Xdoclint:none -encoding UTF-8 \
    -cp "%_javadir/xmlpull/xmlpull.jar" -d apidocs @sources.list

%install
install -Dm0644 AXMLPrinter2.jar %buildroot%_javadir/AXMLPrinter2.jar
mkdir -p %buildroot%_javadocdir/%name
cp -a apidocs/. %buildroot%_javadocdir/%name/

%check
# Use the installed layout and validate upstream's four binary XML fixtures.
ln -s "%_javadir/xmlpull" %buildroot%_javadir/xmlpull
for fixture in test.xml test1.xml test2.xml test3.xml; do
    java -jar %buildroot%_javadir/AXMLPrinter2.jar "$fixture" > decoded.xml
    test "$(xmllint --xpath 'name(/*)' decoded.xml)" = LinearLayout
done
rm %buildroot%_javadir/xmlpull

%files
%doc LICENSE-Apache-2.0.txt
%_javadir/AXMLPrinter2.jar

%files javadoc
%_javadocdir/%name

%changelog
* Wed Dec 09 2026 Ivan Khanas <xeno@altlinux.org> 20081010-alt1
- Initial build for ALT.
