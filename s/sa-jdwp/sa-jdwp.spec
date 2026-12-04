%define _unpackaged_files_terminate_build 1

Name: sa-jdwp
Version: 1.25
Release: alt1

Summary: Java Serviceability Agent to JDWP adapter
License: GPL-2.0-only WITH Classpath-exception-2.0
Group: Development/Java
URL: https://github.com/JetBrains/jdk-sa-jdwp
VCS: https://github.com/JetBrains/jdk-sa-jdwp
BuildArch: noarch
# JBR Build JDK is available on these two architectures.
ExclusiveArch: x86_64 aarch64

Source0: %{name}-%{version}.tar
Patch0: sa-jdwp-gradle9.patch
Patch1: 0001-Read-the-initiating-loader-dictionaries-on-HotSpot-2.patch
Patch2: 0002-Resolve-concrete-metadata-types-on-optimized-Linux-H.patch

BuildRequires(pre): rpm-macros-gradle
# Select the Java 21 alternative before xgradle resolves /usr/bin/java.
BuildRequires(pre): java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: jbr-build-jdk
BuildRequires: java-1.8.0-openjdk-devel
BuildRequires: java-11-openjdk-devel
BuildRequires: java-17-openjdk-devel

%description
The sa-jdwp library adapts the Java Serviceability Agent to the Java Debug
Wire Protocol, allowing Java debuggers to attach to JVMs across JDK versions.

%prep
%setup -q
%patch0 -p1
%patch1 -p1
%patch2 -p1

%build
# Gradle and the xgradle CLI use the system Java launcher.
test "$(readlink -f /usr/bin/java)" = \
    "$(readlink -f /usr/lib/jvm/java-21-openjdk/bin/java)"
# Build Java 6 bytecode with the stock JDK 8 compiler. The legacy
# adapter resolves changed HotSpot SA methods on the target JDK 6/7.
# JDK 11 and 17 compile the Java 10 and 13 compatibility sources.
%gradle_publish \
    -PJDK_1_8=/usr/lib/jvm/java-1.8.0-openjdk \
    -PJDK_10=/usr/lib/jvm/java-11-openjdk \
    -PJDK_13=/usr/lib/jvm/java-17-openjdk \
    -PJDK_25="$(rpm -ql jbr-build-jdk | sed -n 's|/bin/javac$||p')"

%install
%gradle_register --artifacts=sa-jdwp
%gradle_install

%files -f .mfiles
%doc LICENSE.txt README.md

%changelog
* Mon Nov 30 2026 Ivan Khanas <xeno@altlinux.org> 1.25-alt1
- Initial build for ALT.
