%define _unpackaged_files_terminate_build 1

Name: xtext
Version: 2.45.0
Release: alt1

Summary: Runtime library for Eclipse Xtext languages
License: EPL-2.0
Group: Development/Java
URL: https://eclipse.dev/Xtext/
VCS: https://github.com/eclipse-xtext/xtext.git

BuildArch: noarch
Source: %name-%version.tar
Patch0: 0001-Build-Xbase-Lib-with-standalone-Maven.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: mvn(com.google.guava:guava-testlib)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)

%description
Eclipse Xtext Xbase runtime library, providing the Java API used by Xbase
language implementations and Xtend-generated code.

%javadoc_package

%prep
%setup
%autopatch -p1

%build
cd org.eclipse.xtext.xbase.lib
%mvn_build -s

%install
cd org.eclipse.xtext.xbase.lib
%mvn_install
mv .mfiles-javadoc ..

%files -f org.eclipse.xtext.xbase.lib/.mfiles-org.eclipse.xtext.xbase.lib
%doc LICENSE NOTICE.md

%changelog
* Tue Dec 01 2026 Ivan Khanas <xeno@altlinux.org> 2.45.0-alt1
- Initial build for ALT.
