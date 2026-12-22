%define _unpackaged_files_terminate_build 1

Name: java-sizeof
Version: 0.0.5
Release: alt1

Summary: Memory size estimation for Java objects
License: Apache-2.0
Group: Development/Java
URL: https://central.sonatype.com/artifact/com.carrotsearch/java-sizeof
Source0: %name-%version.tar
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: javapackages-local
BuildRequires: mvn(org.sonatype.oss:oss-parent:pom:)

%description
Java SizeOf estimates the size of Java objects and their referenced objects.

%package javadoc
Summary: API documentation for %name
Group: Development/Documentation

%description javadoc
API documentation for Java SizeOf.

%prep
%setup

%build
mkdir -p build/classes
javac -source 8 -target 8 -encoding UTF-8 -d build/classes src/com/carrotsearch/sizeof/*.java
jar --create --file build/%name.jar -C build/classes .
javadoc -quiet -encoding UTF-8 -Xdoclint:all,-missing -d build/javadoc src/com/carrotsearch/sizeof/*.java

%install
%mvn_artifact pom.xml build/%name.jar
%mvn_file :%name %name
%mvn_install -J build/javadoc

%files -f .mfiles
%doc LICENSE

%files javadoc -f .mfiles-javadoc

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 0.0.5-alt1
- Initial build for ALT.
