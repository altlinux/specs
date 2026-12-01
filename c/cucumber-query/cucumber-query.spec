%define _unpackaged_files_terminate_build 1

Name: cucumber-query
Version: 16.4.0
Release: alt1

Summary: Query API for Cucumber messages
License: MIT
Group: Development/Java
URL: https://github.com/cucumber/query
VCS: https://github.com/cucumber/query.git

Source0: %name-%version.tar
Source1: %name-%version-testdata.tar
Patch0: cucumber-query-test-modules.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires: mvn(com.google.errorprone:error_prone_core)
BuildRequires: mvn(io.cucumber:cucumber-parent:pom:)
BuildRequires: mvn(io.cucumber:messages)
BuildRequires: mvn(io.cucumber:messages-ndjson)
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(org.assertj:assertj-bom:pom:)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(tools.jackson.core:jackson-databind)
BuildRequires: mvn(tools.jackson:jackson-bom:pom:)

%description
Java API for querying relationships and results in a Cucumber message stream.

%package javadoc
Summary: API documentation for Cucumber Query
Group: Development/Documentation

%description javadoc
API documentation for the Cucumber Query Java library.

%prep
%setup -q -c -a 1
%autopatch -p1
%pom_xpath_set \
    "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId='junit-bom']/pom:version" \
    5.14.4 java
%pom_xpath_set \
    "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:artifactId='assertj-bom']/pom:version" \
    3.27.3 java
%pom_add_dep org.apiguardian:apiguardian-api:1.1.2:test java
%pom_remove_plugin :maven-checkstyle-plugin java
# Bnd still generates an OSGi manifest without the unavailable Tycho verifier.
%pom_remove_plugin org.eclipse.tycho:tycho-wrap-plugin java

cd java
%mvn_package : %name

%build
cd java
# The offline RPM lifecycle does not invoke the site and deploy plugins.
%mvn_build -s -- -Denforcer.skipRules=RequirePluginVersions

%install
cd java
%mvn_install

%files -f java/.mfiles-%name
%doc java/LICENSE

%files javadoc -f java/.mfiles-javadoc

%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 16.4.0-alt1
- Initial build for ALT.
