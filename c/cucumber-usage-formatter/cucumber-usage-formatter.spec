%define _unpackaged_files_terminate_build 1

Name: cucumber-usage-formatter
Version: 0.4.0
Release: alt1

Summary: Step definition usage reports for Cucumber
License: MIT
Group: Development/Java
URL: https://github.com/cucumber/usage-formatter
VCS: https://github.com/cucumber/usage-formatter.git

Source0: %name-%version.tar
Source1: %name-%version-testdata.tar
Source2: LICENSE

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires: mvn(com.google.errorprone:error_prone_core)
BuildRequires: mvn(io.cucumber:cucumber-parent:pom:)
BuildRequires: mvn(io.cucumber:messages)
BuildRequires: mvn(io.cucumber:messages-ndjson)
BuildRequires: mvn(io.cucumber:query)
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
Write usage statistics for Cucumber step definitions in JSON or text.

%package javadoc
Summary: API documentation for Cucumber Usage Formatter
Group: Development/Documentation

%description javadoc
API documentation for the Cucumber Usage Formatter Java library.

%prep
%setup -q -c -a 1
install -pm0644 %SOURCE2 LICENSE
%pom_remove_plugin org.apache.maven.plugins:maven-checkstyle-plugin java
%pom_remove_plugin org.eclipse.tycho:tycho-wrap-plugin java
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
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 0.4.0-alt1
- Initial build for ALT.
