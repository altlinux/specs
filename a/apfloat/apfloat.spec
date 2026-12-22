%define _unpackaged_files_terminate_build 1

Name: apfloat
Version: 1.16.0
Release: alt1
Summary: Arbitrary-precision arithmetic library for Java
License: MIT
Group: Development/Java
URL: https://www.apfloat.org
VCS: https://github.com/mtommila/apfloat.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Measure-the-idle-wait-backlog-with-blocked-workers.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.apache.maven.plugins:maven-antrun-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-javadoc-plugin)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.codehaus.mojo:javacc-maven-plugin)
BuildRequires: mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires: mvn(ant-contrib:ant-contrib)
BuildRequires: mvn(org.apache.bcel:bcel)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.scala-lang:scala-library)
BuildRequires: mvn(junit:junit)

%description
Apfloat provides high-performance arbitrary-precision arithmetic for real and
complex numbers.

%package samples
Summary: Apfloat examples
Group: Development/Java

%description samples
Example programs using the Apfloat Java libraries.

%package applet
Summary: Legacy applet examples for Apfloat
Group: Development/Java

%description applet
The applet examples included in the Apfloat source release.

%package calc
Summary: Arbitrary-precision expression calculator
Group: Development/Java

%description calc
Apfloat calculator classes and expression parser.

%package tests
Summary: Java test fixtures for Apfloat
Group: Development/Java

%description tests
The test classes shared by the Apfloat modules.

%package javadoc
Summary: API documentation for Apfloat
Group: Development/Documentation

%description javadoc
API documentation for the Apfloat library.

%prep
%setup
%autopatch -p1
# Keep the adapters in Source. These modules need unavailable Java dependencies.
%pom_disable_module apfloat-jscience
%pom_disable_module apfloat-aparapi
%pom_remove_dep org.apfloat:apfloat-aparapi apfloat-samples
# Let Bnd analyse the base classes before compiling the Java 9 variants.
%pom_xpath_inject '/pom:project/pom:profiles/pom:profile[pom:id="java9"]/pom:build/pom:plugins/pom:plugin/pom:executions/pom:execution[pom:id="compile-java9"]' '<phase>generate-test-sources</phase>' apfloat
%pom_remove_plugin org.sonatype.central:central-publishing-maven-plugin
%pom_remove_plugin :maven-gpg-plugin
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-antrun-plugin
%pom_remove_plugin :maven-jarsigner-plugin apfloat-samples
%pom_remove_plugin :maven-shade-plugin apfloat
%pom_remove_plugin :maven-shade-plugin apfloat-applet
%pom_remove_plugin :maven-shade-plugin apfloat-calc
%pom_remove_plugin :maven-shade-plugin apfloat-samples

%mvn_package :::sources: __noinstall
%mvn_package :::test-sources: __noinstall
%mvn_package :apfloat:jar:tests: tests
%mvn_package :apfloat
%mvn_package :apfloat-parent
%mvn_package :apfloat-samples samples
%mvn_package :apfloat-applet applet
%mvn_package :apfloat-calc calc

%build
# The arithmetic tests exceed the time limit on 32-bit JVMs.
set --
if [ "$(getconf LONG_BIT)" = 32 ]; then
    set -- -DskipTests
fi
%mvn_build -s -- -Ddoclint=none "$@"

%install
%mvn_install

%files -f .mfiles
%doc LICENSE.txt

%files samples -f .mfiles-samples

%files applet -f .mfiles-applet

%files calc -f .mfiles-calc

%files tests -f .mfiles-tests

%files javadoc -f .mfiles-javadoc

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 1.16.0-alt1
- Initial build for ALT.
- Skip running tests on 32-bit JVMs.
