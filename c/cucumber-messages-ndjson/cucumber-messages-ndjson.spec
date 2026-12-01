%define _unpackaged_files_terminate_build 1

Name: cucumber-messages-ndjson
Version: 0.6.0
Release: alt1

Summary: NDJSON implementation for Java Cucumber Messages
License: MIT
Group: Development/Java
URL: https://github.com/cucumber/messages-ndjson
VCS: https://github.com/cucumber/messages-ndjson.git

Source0: %name-%version.tar
Source1: %name-%version-testdata.tar
Source2: LICENSE
Patch0: cucumber-messages-ndjson-system-java.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(com.fasterxml.jackson.datatype:jackson-datatype-jdk8)
BuildRequires: mvn(com.google.errorprone:error_prone_core)
BuildRequires: mvn(io.cucumber:cucumber-parent:pom:)
BuildRequires: mvn(io.cucumber:messages)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(org.assertj:assertj-bom:pom:)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(tools.jackson.core:jackson-databind)
BuildRequires: mvn(tools.jackson:jackson-bom:pom:)

%description
Serialize and deserialize Cucumber Messages as newline-delimited JSON using
Jackson 2 or Jackson 3.

%package javadoc
Summary: API documentation for Cucumber Messages NDJSON
Group: Development/Documentation

%description javadoc
API documentation for the Cucumber Messages NDJSON Java library.

%prep
%setup -q -c -a 1
install -pm0644 %SOURCE2 LICENSE
%patch0 -p1
# The packaged fixture-driven tests use neither declaration.
%pom_remove_dep io.cucumber:compatibility-kit java
%pom_remove_dep org.skyscreamer:jsonassert java
%pom_remove_plugin org.apache.maven.plugins:maven-checkstyle-plugin java
%pom_xpath_set \
    "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:groupId='org.junit' and pom:artifactId='junit-bom']/pom:version" \
    5.14.4 java
%pom_add_dep org.apiguardian:apiguardian-api:1.1.2:test java

cd java
%mvn_package : %name

%build
cd java
# Site and deploy are absent from the offline RPM lifecycle.
%mvn_build -- -Denforcer.skipRules=RequirePluginVersions

%install
cd java
%mvn_install

%files -f java/.mfiles-%name
%doc LICENSE

%files javadoc -f java/.mfiles-javadoc

%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 0.6.0-alt1
- Initial build for ALT.
