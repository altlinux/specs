%define _unpackaged_files_terminate_build 1

Name: intellij-deps-winp
Version: 1.31
Release: alt1

Summary: Windows process management Java library
License: MIT
Group: Development/Java
URL: https://github.com/jenkinsci/winp
VCS: https://github.com/jenkinsci/winp.git
BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-alt.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: maven-clean-plugin
BuildRequires: maven-jar-plugin
BuildRequires: maven-install-plugin
BuildRequires: maven-resources-plugin
BuildRequires: maven-compiler-plugin
BuildRequires: maven-surefire
BuildRequires: mvn(com.github.spotbugs:spotbugs-annotations)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires: mvn(org.openjdk.jmh:jmh-core)
BuildRequires: mvn(org.openjdk.jmh:jmh-generator-annprocess)

%package javadoc
Summary: API documentation for %{name}
Group: Development/Documentation
BuildArch: noarch

%description javadoc
API documentation for the WinP Java library.

%description
WinP provides the Java API used by JetBrains IDEs to manage Windows
processes. This package contains the Java classes for Linux IDE builds.

%prep
%setup -q
%autopatch -p1
rm src/main/resources/winp.dll src/main/resources/winp.x64.dll \
    src/main/resources/sendctrlc.exe src/main/resources/sendctrlc.x64.exe
%mvn_file org.jetbrains.intellij.deps.winp:winp %name

%build
%mvn_build -- -Dmaven.compiler.release=11

%install
%mvn_install

%files -f .mfiles
%doc CHANGELOG.md DEVELOPER.md LICENSE.txt

%files javadoc -f .mfiles-javadoc

%changelog
* Sat Nov 14 2026 Ivan Khanas <xeno@altlinux.org> 1.31-alt1
- Initial build for ALT Linux.
