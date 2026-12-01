%define _unpackaged_files_terminate_build 1
%define java_name cucumber-gherkin
%define java_mvn_install() \
%global java_install_buildroot %{buildroot} \
%define name %{java_name} \
%define buildroot %{java_install_buildroot} \
%mvn_install

Name: cucumber-gherkin-java
Version: 43.0.0
Release: alt1

Summary: Gherkin parser for Java
License: MIT
Group: Development/Java
URL: https://github.com/cucumber/gherkin
VCS: https://github.com/cucumber/gherkin.git

Source0: %name-%version.tar
Source1: %name-%version-testdata.tar
Source2: LICENSE
Source3: gherkin-languages.json
Source4: gherkin.berp

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: jq
BuildRequires: make
BuildRequires: maven-local
BuildRequires: mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires: mvn(com.google.errorprone:error_prone_core)
BuildRequires: mvn(io.cucumber:cucumber-parent:pom:)
BuildRequires: mvn(io.cucumber:messages)
BuildRequires: mvn(io.cucumber:messages-ndjson)
BuildRequires: mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-dependency-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-resources-plugin)
BuildRequires: mvn(org.apiguardian:apiguardian-api)
BuildRequires: mvn(org.assertj:assertj-bom:pom:)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires: mvn(org.codehaus.mojo:exec-maven-plugin)
BuildRequires: mvn(org.freemarker:freemarker)
BuildRequires: mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-params)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.openjdk.jmh:jmh-core)
BuildRequires: mvn(org.openjdk.jmh:jmh-generator-annprocess)
BuildRequires: mvn(tools.jackson.core:jackson-databind)
BuildRequires: mvn(tools.jackson:jackson-bom:pom:)

%description
Parse Gherkin feature files and compile their scenarios into Cucumber
Messages using the Java API.

%package -n %java_name
Summary: Gherkin parser for Java
Group: Development/Java

%description -n %java_name
Parse Gherkin feature files and compile their scenarios into Cucumber
Messages using the Java API.

%package -n %java_name-javadoc
Summary: API documentation for Gherkin
Group: Development/Documentation

%description -n %java_name-javadoc
API documentation for the Gherkin Java library.

%prep
%setup -q -c -a 1
install -pm0644 %SOURCE2 %SOURCE3 %SOURCE4 .
%pom_set_parent io.cucumber:cucumber-parent:5.8.0 java
%pom_remove_plugin org.apache.maven.plugins:maven-checkstyle-plugin java
%pom_xpath_set \
    "pom:dependencyManagement/pom:dependencies/pom:dependency[pom:groupId='org.junit' and pom:artifactId='junit-bom']/pom:version" \
    5.14.4 java
%pom_xpath_set \
    "pom:dependencies/pom:dependency[pom:groupId='io.cucumber' and pom:artifactId='messages-ndjson']/pom:version" \
    0.6.0 java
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

%check
cd java
# Use the classes already built by Maven for the upstream acceptance rules.
xmvn --batch-mode --offline org.apache.maven.plugins:maven-dependency-plugin:build-classpath \
    -Dmdep.outputFile=target/acceptance-classpath
classpath="target/test-classes:target/classes:$(cat target/acceptance-classpath)"
# Keep JVM performance-counter warnings out of golden output.
acceptance_java='java -XX:-UsePerfData'
make %_smp_mflags -o bin/lib acceptance \
    "GHERKIN=$acceptance_java --class-path '$classpath' io.cucumber.gherkin.Main" \
    "GHERKIN_GENERATE_TOKENS=$acceptance_java --class-path '$classpath' io.cucumber.gherkin.GenerateTokens"
echo "Gherkin acceptance comparisons: $(find acceptance/testdata -type f | wc -l)"

%files -n %java_name -f java/.mfiles-%java_name
%doc LICENSE

%files -n %java_name-javadoc -f java/.mfiles-javadoc

%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 43.0.0-alt1
- Initial build for ALT.
