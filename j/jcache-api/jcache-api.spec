%define _unpackaged_files_terminate_build 1

Name: jcache-api
Version: 1.1.1
Release: alt1

Summary: Java Caching API and SPI for JSR 107
License: Apache-2.0
Group: Development/Java
URL: https://github.com/jsr107/jsr107spec
VCS: https://github.com/jsr107/jsr107spec
Source0: %name-%version.tar
Patch0: 0001-Use-Jakarta-CDI-for-JCache-annotations.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(jakarta.cdi:jakarta.cdi-api)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.sonatype.oss:oss-parent:pom:)

%description
JCache is the standard Java API for configuring and using caches that
implement JSR 107.

%prep
%setup -q
%autopatch -p1
%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-javadoc-plugin
%pom_remove_plugin :maven-checkstyle-plugin
%pom_remove_plugin :maven-site-plugin
%pom_remove_plugin :maven-clover2-plugin
%pom_change_dep junit:junit junit:junit:4.13.2
plugins='pom:project/pom:build/pom:plugins/pom:plugin'
compiler="$plugins[pom:artifactId='maven-compiler-plugin']"
bundle="$plugins[pom:artifactId='maven-bundle-plugin']"
%pom_xpath_set "$compiler/pom:version" 3.14.0
%pom_xpath_set "$compiler/pom:configuration/pom:source" 8
%pom_xpath_set "$compiler/pom:configuration/pom:target" 8
%pom_xpath_set \
    "$plugins[pom:artifactId='maven-jar-plugin']/pom:version" 3.2.2
%pom_xpath_set "$bundle/pom:version" 5.1.9
%pom_xpath_inject "$bundle/pom:configuration/pom:instructions" \
    '<_reproducible>true</_reproducible>'

%build
%mvn_package :cache-api %name
source_timestamp=$(stat -c %%Y LICENSE.txt)
%mvn_build -s -j -- -Dproject.build.outputTimestamp="$source_timestamp"

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE.txt

%changelog
* Mon Nov 23 2026 Ivan Khanas <xeno@altlinux.org> 1.1.1-alt1
- Initial build for ALT.
