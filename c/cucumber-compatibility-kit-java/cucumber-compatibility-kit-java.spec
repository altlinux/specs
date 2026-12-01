%define _unpackaged_files_terminate_build 1
%define java_name cucumber-compatibility-kit
%define java_mvn_install() \
%global java_install_buildroot %{buildroot} \
%define name %{java_name} \
%define buildroot %{java_install_buildroot} \
%mvn_install

Name: cucumber-compatibility-kit-java
Version: 31.0.2
Release: alt1

Summary: Java helpers and fixtures for Cucumber compatibility tests
License: MIT
Group: Development/Java
URL: https://github.com/cucumber/compatibility-kit
VCS: https://github.com/cucumber/compatibility-kit.git

Source0: %name-%version.tar
Source1: %name-%version-samples.tar
Source2: LICENSE
Patch0: cucumber-compatibility-kit-sample-tests.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(com.google.errorprone:error_prone_core)
BuildRequires: mvn(io.cucumber:cucumber-parent:pom:)
BuildRequires: mvn(io.cucumber:messages)
BuildRequires: mvn(org.apache.maven.plugins:maven-resources-plugin)
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(org.assertj:assertj-bom:pom:)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit:junit-bom:pom:)

%description
Cucumber Compatibility Kit supplies Java tooling to interleave messages
for test cases and sample Gherkin features with their expected messages.

%package -n %java_name
Summary: Java helpers and fixtures for Cucumber compatibility tests
Group: Development/Java

%description -n %java_name
Cucumber Compatibility Kit supplies Java tooling to interleave messages
for test cases and sample Gherkin features with their expected messages.

%package -n %java_name-javadoc
Summary: API documentation for Cucumber Compatibility Kit
Group: Development/Documentation

%description -n %java_name-javadoc
API documentation for the Cucumber Compatibility Kit Java library.

%prep
%setup -q -c -a 1
install -pm0644 %SOURCE2 LICENSE
%patch0 -p1
%pom_remove_plugin org.apache.maven.plugins:maven-checkstyle-plugin java
%pom_xpath_set \
    "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:groupId='org.junit' and pom:artifactId='junit-bom']/pom:version" \
    5.14.4 java
%pom_add_dep org.apiguardian:apiguardian-api:1.1.2:test java

cd java
%mvn_package : %java_name

%build
cd java
# Site and deploy are absent from the offline RPM lifecycle.
%mvn_build -- -Denforcer.skipRules=RequirePluginVersions

%install
cd java
%java_mvn_install

%files -n %java_name -f java/.mfiles-%java_name
%doc LICENSE

%files -n %java_name-javadoc -f java/.mfiles-javadoc

%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 31.0.2-alt1
- Initial build for ALT.
