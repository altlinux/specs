%define _unpackaged_files_terminate_build 1

Name: cucumber-teamcity-formatter
Version: 0.5.0
Release: alt1

Summary: TeamCity Formatter
License: MIT
Group: Development/Java
URL: https://github.com/cucumber/teamcity-formatter
VCS: https://github.com/cucumber/teamcity-formatter.git
BuildArch: noarch

Source: %name-%version.tar
Patch: %name-test-nullable.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires: mvn(com.google.errorprone:error_prone_core)
BuildRequires: mvn(io.cucumber:compatibility-kit)
BuildRequires: mvn(io.cucumber:cucumber-parent:pom:)
BuildRequires: mvn(io.cucumber:messages)
BuildRequires: mvn(io.cucumber:messages-ndjson)
BuildRequires: mvn(io.cucumber:query)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(org.assertj:assertj-bom:pom:)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.testng:testng)
BuildRequires: mvn(tools.jackson.core:jackson-databind)
BuildRequires: mvn(tools.jackson:jackson-bom:pom:)

%description
Render Cucumber Messages as TeamCity service messages.

%prep
%setup -q
%autopatch -p1
%pom_remove_plugin org.apache.maven.plugins:maven-checkstyle-plugin java
%pom_remove_plugin org.eclipse.tycho:tycho-wrap-plugin java
%pom_xpath_set \
    "pom:dependencies/pom:dependency[pom:groupId='io.cucumber' and pom:artifactId='compatibility-kit']/pom:version" \
    31.0.2 java
%pom_xpath_set \
    "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:groupId='org.junit' and pom:artifactId='junit-bom']/pom:version" \
    5.14.4 java
%pom_add_dep org.apiguardian:apiguardian-api:1.1.2:test java
cd java
%mvn_package io.cucumber:teamcity-formatter %name

%build
cd java
%mvn_build -s -j -- -Denforcer.skipRules=RequirePluginVersions

%install
cd java
%mvn_install

%files -f java/.mfiles-%name
%doc LICENSE

%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 0.5.0-alt1
- Initial build for ALT.
