%define _unpackaged_files_terminate_build 1

Name: fest-util
Version: 1.2.5
Release: alt1

Summary: FEST utility methods
License: Apache-2.0
Group: Development/Java
URL: https://github.com/alexruiz/fest-util
VCS: https://github.com/alexruiz/fest-util

Source0: %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: java-17-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-resources-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-surefire-plugin)

BuildArch: noarch

%description
Utility methods used by FEST modules.

%package javadoc
Summary: Javadoc for FEST Util
Group: Development/Java
BuildArch: noarch

%description javadoc
API documentation for FEST Util.

%prep
%setup -q
# Parent fest:1.0.15 only supplies build metadata and is not packaged in Sisyphus.
%pom_remove_parent
# Keep the actual upstream GAV when removing the unavailable build-only parent.
sed -i \
    '/<artifactId>fest-util<\/artifactId>/i\  <groupId>org.easytesting</groupId>' \
    pom.xml
# The existing tests use JUnit only; Mockito is an unused upstream test dependency.
%pom_remove_dep junit:junit
%pom_add_dep junit:junit:4.13.2:test
%pom_remove_dep org.mockito:mockito-all
%pom_add_plugin org.apache.maven.plugins:maven-compiler-plugin:3.14.0 . \
    '<configuration><release>8</release></configuration>'
%pom_add_plugin org.apache.maven.plugins:maven-jar-plugin:3.2.2
%pom_add_plugin org.apache.maven.plugins:maven-resources-plugin:3.5.0
%pom_add_plugin org.apache.maven.plugins:maven-surefire-plugin:3.5.6

%build
%mvn_build -s

%install
%mvn_install

%files -f .mfiles-fest-util
%doc LICENSE.txt README.md

%files javadoc
%{_javadocdir}/fest-util
%doc LICENSE.txt

%changelog
* Sun Nov 22 2026 Ivan Khanas <xeno@altlinux.org> 1.2.5-alt1
- Update to upstream release 1.2.5 and build with XMvn.

* Mon Jul 28 2014 Igor Vlasenko <viy@altlinux.ru> 1.2.0-alt2_6jpp7
- new release

* Mon Jul 14 2014 Igor Vlasenko <viy@altlinux.ru> 1.2.0-alt2_4jpp7
- NMU rebuild to move poms and fragments

* Sun Sep 09 2012 Igor Vlasenko <viy@altlinux.ru> 1.2.0-alt1_4jpp7
- new version

* Mon Aug 27 2012 Igor Vlasenko <viy@altlinux.ru> 1.1.3-alt4_0.r1039.1jpp7
- fixed build

* Thu Mar 15 2012 Igor Vlasenko <viy@altlinux.ru> 1.1.3-alt3_0.r1039.1jpp7
- fixed build with maven3

* Tue Feb 22 2011 Igor Vlasenko <viy@altlinux.ru> 1.1.3-alt3_0.r1039.1jpp6
- added maven2-plugin-resources dep

* Sun Jan 09 2011 Igor Vlasenko <viy@altlinux.ru> 1.1.3-alt2_0.r1039.1jpp6
- fixed build

* Fri Sep 03 2010 Igor Vlasenko <viy@altlinux.ru> 1.1.3-alt1_0.r1039.1jpp6
- new version
