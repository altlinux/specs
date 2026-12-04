%define _unpackaged_files_terminate_build 1

Name: jetbrains-java-atk-wrapper
Version: 271.42
Release: alt1

Summary: JetBrains Java accessibility bridge for AT-SPI
License: LGPL-2.1-or-later
Group: Development/Java
URL: https://github.com/JetBrains/intellij-deps-java-atk-wrapper
VCS: https://github.com/JetBrains/intellij-deps-java-atk-wrapper.git

Source0: %name-%version.tar
Source1: java-atk-wrapper.pom
Patch0: 0001-Load-a-separately-installed-JetBrains-JNI-library-an.patch

ExclusiveArch: x86_64 aarch64

BuildRequires(pre): rpm-macros-java
BuildRequires: gcc-c++
BuildRequires: autoconf
BuildRequires: autoconf-archive
BuildRequires: automake
BuildRequires: libtool
BuildRequires: pkgconfig
BuildRequires: libatk-devel
BuildRequires: glib2-devel
BuildRequires: at-spi2-atk-devel
BuildRequires: libat-spi2-core-devel
BuildRequires: gobject-introspection-devel
BuildRequires: pkgconfig(dbus-1)
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: rpm-build-java
BuildRequires: xprop
BuildRequires: fonts-ttf-dejavu
BuildRequires: mvn(com.univocity:univocity-parsers)
BuildRequires: mvn(info.picocli:picocli)
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.platform:junit-platform-commons)
BuildRequires: mvn(org.junit.platform:junit-platform-console)
BuildRequires: mvn(org.junit.platform:junit-platform-engine)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.opentest4j:opentest4j)

Requires: java
Requires: xprop
Requires: /usr/bin/dbus-send

%description
This fork connects Java Swing accessibility to the AT-SPI stack. The
JetBrains Java wrapper uses its own JNI library alongside the GNOME wrapper.

%prep
%setup -q
%autopatch -p1

%build
%autoreconf
junit_console=$(xmvn-resolve -c org.junit.platform:junit-platform-console)
%configure \
--enable-java-tests --enable-native-tests \
JUNIT_CONSOLE_JAR="$junit_console" \
--enable-modular-jar \
--with-jardir=%_javadir/%name \
--with-propertiesdir=%_datadir/%name
%make

%install
%makeinstall_std -C jni
install -Dm644 wrapper/accessibility.properties \
    %buildroot%_datadir/%name/accessibility.properties
%mvn_artifact %{SOURCE1} wrapper/java-atk-wrapper.jar
%mvn_install

%check
junit_classpath=
for coordinate in \
    info.picocli:picocli \
    org.apiguardian:apiguardian-api \
    org.junit.jupiter:junit-jupiter-api \
    org.junit.jupiter:junit-jupiter-engine \
    org.junit.platform:junit-platform-commons \
    org.junit.platform:junit-platform-console \
    org.junit.platform:junit-platform-engine \
    org.junit.platform:junit-platform-launcher \
    org.opentest4j:opentest4j \
    com.univocity:univocity-parsers; do
    jar=$(xmvn-resolve -c "$coordinate")
    test -r "$jar"
    junit_classpath="${junit_classpath:+$junit_classpath:}$jar"
done
%make check JUNIT_TEST_CLASSPATH="$junit_classpath" JUNIT_REPORT_OPTIONS=

%files -f .mfiles
%doc COPYING.LESSER README.md docs
%_libdir/libjetbrains-atk-wrapper.so
%_datadir/%name/

%changelog
* Thu Dec 03 2026 Ivan Khanas <xeno@altlinux.org> 271.42-alt1
- Initial build for ALT.
