%define _unpackaged_files_terminate_build 1
%define java_name cucumber-ci-environment

Name: cucumber-ci-environment-java
Version: 15.1.0
Release: alt1

Summary: Java library for detecting continuous integration environments
License: MIT
Group: Development/Java
URL: https://github.com/cucumber/ci-environment
VCS: https://github.com/cucumber/ci-environment.git

Source0: %name-%version.tar
Source1: %name-%version-testdata.tar
Source2: CiEnvironments.json

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires: mvn(com.google.errorprone:error_prone_core)
BuildRequires: mvn(io.cucumber:cucumber-parent:pom:)
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(org.assertj:assertj-bom:pom:)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires: mvn(org.freemarker:freemarker)
BuildRequires: mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(tools.jackson.core:jackson-databind)
BuildRequires: mvn(tools.jackson:jackson-bom:pom:)

%description
The Cucumber CI Environment library detects continuous integration
providers and extracts build information from environment variables.

%package -n %java_name
Summary: Java library for detecting continuous integration environments
Group: Development/Java

%description -n %java_name
The Cucumber CI Environment library detects continuous integration
providers and extracts build information from environment variables.

%package -n %{java_name}-javadoc
Summary: API documentation for Cucumber CI Environment
Group: Development/Documentation

%description -n %{java_name}-javadoc
API documentation for the Cucumber CI Environment Java library.

%prep
%setup -q -c -a 1
install -pm0644 %SOURCE2 CiEnvironments.json
%pom_xpath_set \
    "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId='junit-bom']/pom:version" \
    5.14.4 java
%pom_xpath_set \
    "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId='assertj-bom']/pom:version" \
    3.27.3 java
%pom_xpath_set \
    "pom:dependencies/pom:dependency[pom:artifactId='freemarker']/pom:version" \
    2.3.32 java
# JUnit uses API Guardian annotations during compilation of its tests.
%pom_add_dep org.apiguardian:apiguardian-api:1.1.2:test java
%pom_remove_plugin :maven-checkstyle-plugin java
# The Tycho verifier is unavailable. Bnd still builds the OSGi manifest.
%pom_remove_plugin org.eclipse.tycho:tycho-wrap-plugin java

cd java
%mvn_package : %java_name

%build
cd java
# The offline RPM lifecycle does not invoke the site and deploy plugins.
%mvn_build -- -Denforcer.skipRules=RequirePluginVersions

# Preserve the Java package paths while keeping the new SOURCE buildroot.
%define java_mvn_install() \
%global java_buildroot %{buildroot} \
%define name %{java_name} \
%define buildroot %{java_buildroot} \
%mvn_install

%install
cd java
%java_mvn_install

%files -n %java_name -f java/.mfiles-%java_name
%doc java/LICENSE

%files -n %{java_name}-javadoc -f java/.mfiles-javadoc

%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 15.1.0-alt1
- Initial build for ALT.
