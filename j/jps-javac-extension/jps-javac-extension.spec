%define _unpackaged_files_terminate_build 1

Name: jps-javac-extension
Version: 11
Release: alt1

Summary: Javac AST reference collector for JPS
License: Apache-2.0
Group: Development/Java
URL: https://github.com/JetBrains/jps-javac-extension
VCS: https://github.com/JetBrains/jps-javac-extension.git

Source0: %name-%version.tar
Source1: build.gradle
Source2: settings.gradle
Source3: jps-javac-extension.pom
Source4: InstrumentClasses.java

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-17-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(org.jetbrains:annotations)
BuildRequires: mvn(com.jetbrains.intellij.java:java-compiler-instrumentation-util)
BuildRequires: mvn(org.ow2.asm:asm)
BuildRequires: mvn(org.ow2.asm:asm-commons)
BuildRequires: mvn(org.ow2.asm:asm-tree)

%description
JPS collector for Java compiler references, declarations, imports and type
casts, including serialization for incremental compilation and indexing.

%prep
%setup
cp %SOURCE1 build.gradle
cp %SOURCE2 settings.gradle
mkdir -p .gear
cp %SOURCE3 .gear/upstream.pom
cp %SOURCE4 .gear/InstrumentClasses.java

%build
%gradle_publish

%install
%gradle_register --artifacts=jps-javac-extension
%gradle_install

%files -f .mfiles
%doc LICENSE.txt

%changelog
* Wed Nov 04 2026 Ivan Khanas <xeno@altlinux.org> 11-alt1
- Initial build for ALT.
