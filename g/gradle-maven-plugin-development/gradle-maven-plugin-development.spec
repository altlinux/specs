%define _unpackaged_files_terminate_build 1

Name: gradle-maven-plugin-development
Version: 1.0.3
Release: alt2

Summary: Gradle plugin that generates Apache Maven plugin descriptors
License: Apache-2.0
Group: Development/Java
URL: https://github.com/gradlex-org/maven-plugin-development
VCS: https://github.com/gradlex-org/maven-plugin-development.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Build-the-Gradlex-Maven-plugin-with-the-standard-Gra.patch
Patch1: 0002-Import-XmlSlurper-from-its-current-Groovy-package.patch
Patch2: 0003-Compile-the-Spock-tests-with-the-system-Groovy.patch
Patch3: 0004-Use-the-canonical-Eclipse-Sisu-coordinate.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(com.thoughtworks.qdox:qdox)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.apache.groovy:groovy-ant)
BuildRequires: mvn(org.apache.maven:maven-plugin-api)
BuildRequires: mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildRequires: mvn(org.apache.maven.plugin-tools:maven-plugin-tools:pom:)
BuildRequires: mvn(org.apache.maven.plugin-tools:maven-plugin-tools-annotations)
BuildRequires: mvn(org.apache.maven.plugin-tools:maven-plugin-tools-api)
BuildRequires: mvn(org.apache.maven.plugin-tools:maven-plugin-tools-generators)
BuildRequires: mvn(org.apache.maven.plugin-tools:maven-plugin-tools-java)
BuildRequires: mvn(org.codehaus.plexus:plexus-velocity)
BuildRequires: mvn(org.junit.vintage:junit-vintage-engine)
BuildRequires: mvn(org.eclipse.sisu:org.eclipse.sisu.plexus)
BuildRequires: mvn(org.spockframework:spock-core)
BuildRequires: mvn(org.spockframework:spock-junit4)

%description
The GradleX Maven Plugin Development plugin generates plugin descriptors
and help goals using Maven Plugin Tools.

%prep
%setup
%autopatch -p1

%build
%gradle_publish

%install
artifact=%_mavenrepolocal/repository/org/gradlex/maven-plugin-development
marker=org.gradlex.maven-plugin-development.gradle.plugin
%mvn_artifact "$artifact/%version/maven-plugin-development-%version.pom" \
    "$artifact/%version/maven-plugin-development-%version.jar"
%mvn_artifact "$artifact/$marker/%version/$marker-%version.pom"
%gradle_install

%check
gradle --offline test --tests '*FileUtilsTest'

%files -f .mfiles
%doc LICENSE.txt

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 1.0.3-alt2
- Fix FTBFS: resolve Eclipse Sisu without the ambiguous legacy coordinates.

* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 1.0.3-alt1
- Initial build for ALT.
