%define _unpackaged_files_terminate_build 1

Name: segment
Version: 2.0.4
Release: alt2
Summary: Java library for text segmentation using SRX rules
License: MIT
Group: Development/Java
URL: https://github.com/loomchild/segment
VCS: https://github.com/loomchild/segment
Source0: %name-%version.tar
Patch0: segment-%version-system.patch
BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: jaxb-xjc
BuildRequires: mvn(commons-logging:commons-logging)
BuildRequires: mvn(jakarta.xml.bind:jakarta.xml.bind-api)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-runtime)
BuildRequires: mvn(junit:junit)

%description
Segment is a Java library for splitting text into segments according to
Segmentation Rules eXchange (SRX) language rules.

%prep
%setup -q
%patch0 -p1
%pom_change_dep commons-logging:commons-logging commons-logging:commons-logging:1.4.0 segment/pom.xml
%pom_remove_dep com.sun.xml.bind:jaxb-core segment/pom.xml
%pom_change_dep javax.xml.bind:jaxb-api jakarta.xml.bind:jakarta.xml.bind-api:4.0.5 segment/pom.xml
%pom_change_dep com.sun.xml.bind:jaxb-impl org.glassfish.jaxb:jaxb-runtime:4.0.9 segment/pom.xml
%pom_change_dep junit:junit:4.13.1 junit:junit:4.13.2 segment/pom.xml
%pom_xpath_remove 'pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:source' segment/pom.xml
%pom_xpath_remove 'pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration/pom:target' segment/pom.xml
%pom_xpath_inject 'pom:build/pom:plugins/pom:plugin[pom:artifactId="maven-compiler-plugin"]/pom:configuration' '<release>11</release>' segment/pom.xml
%pom_remove_plugin org.jvnet.jaxb2.maven2:maven-jaxb2-plugin segment/pom.xml
%pom_remove_plugin org.apache.maven.plugins:maven-release-plugin segment/pom.xml
%pom_remove_plugin org.apache.maven.plugins:maven-gpg-plugin segment/pom.xml
%pom_remove_plugin org.sonatype.plugins:nexus-staging-maven-plugin segment/pom.xml
%pom_remove_plugin :maven-source-plugin segment/pom.xml
%pom_remove_plugin org.apache.maven.plugins:maven-javadoc-plugin segment/pom.xml

%build
xjc -no-header -d segment/src/main/java \
    -p net.loomchild.segment.srx.io.bind \
    segment/src/main/resources/net/loomchild/segment/res/xml/srx20.xsd
%mvn_package net.loomchild:segment:jar:tests: __noinstall
%mvn_package net.loomchild:segment %name
%mvn_package net.loomchild:segment-build __noinstall
# Javadoc is NOT_RUN because the pinned upstream plugin is unavailable offline.
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-%name
%doc CHANGELOG.md LICENSE.txt

%changelog
* Sat Nov 28 2026 Ivan Khanas <xeno@altlinux.org> 2.0.4-alt2
- Build with the system Jakarta XML Binding tools and runtime.

* Tue Nov 17 2026 Ivan Khanas <xeno@altlinux.org> 2.0.4-alt1
- Initial build for ALT.
