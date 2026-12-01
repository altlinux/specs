%define _unpackaged_files_terminate_build 1

Name: fest-reflect
Version: 1.4.1
Release: alt1

Summary: FEST reflection library
License: Apache-2.0
Group: Development/Java
URL: https://github.com/alexruiz/fest-reflect
VCS: https://github.com/alexruiz/fest-reflect

Source0: %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: java-17-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.easytesting:fest-util)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-resources-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-surefire-plugin)

BuildArch: noarch

%description
FEST Reflect provides a fluent interface for Java reflection.

%package javadoc
Summary: Javadoc for FEST Reflect
Group: Development/Java
BuildArch: noarch

%description javadoc
API documentation for FEST Reflect.

%prep
%setup -q
# The legacy parent only supplies build metadata and is not packaged in Sisyphus.
%pom_remove_parent
# Preserve the upstream GAV and use the qualified current FEST Util release.
%pom_change_dep org.easytesting:fest-util:1.2.4 org.easytesting:fest-util:1.2.5
# FEST Test 1.2 is unavailable in Sisyphus. Keep independent tests and omit only
# test sources that depend on that test-only provider.
%pom_remove_dep org.easytesting:fest-test
%pom_remove_dep junit:junit
%pom_add_dep junit:junit:4.13.2:test
%pom_remove_dep org.mockito:mockito-all
%pom_add_dep org.mockito:mockito-core:5.24.0:test
sed -i 's/org\.mockito\.Matchers/org.mockito.ArgumentMatchers/g' $(find src/test/java -name '*.java')
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin:3.14.0 . \
    '<configuration><release>8</release><testExcludes><testExclude>**/beanproperty/Property_Test.java</testExclude><testExclude>**/constructor/Constructor_Test.java</testExclude><testExclude>**/field/Field_field_Test.java</testExclude><testExclude>**/field/Field_staticField_Test.java</testExclude><testExclude>**/innerclass/StaticInnerClass_Test.java</testExclude><testExclude>**/method/Method_method_Test.java</testExclude><testExclude>**/method/Method_staticMethod_Test.java</testExclude><testExclude>**/type/Type_Test.java</testExclude><testExclude>**/util/ExpectedFailures.java</testExclude></testExcludes></configuration>'
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin:3.2.2
%pom_add_plugin org.apache.maven.plugins:maven-resources-plugin:3.5.0
%pom_add_plugin org.apache.maven.plugins:maven-surefire-plugin:3.5.6 . \
    '<configuration><includes><include>**/*Test.java</include><include>**/*_Test.java</include></includes></configuration>'

%build
%mvn_build -s

%install
%mvn_install

%files -f .mfiles-fest-reflect
%doc LICENSE.txt

%files javadoc
%{_javadocdir}/fest-reflect

%changelog
* Sun Nov 22 2026 Ivan Khanas <xeno@altlinux.org> 1.4.1-alt1
- Build FEST Reflect 1.4.1 with FEST Util 1.2.5; keep available tests.
