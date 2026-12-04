Name: axis
Version: 1.4
Release: alt5
Epoch: 0

Summary: Apache Axis SOAP toolkit for Java
License: Apache-2.0
Group: Development/Java
URL: https://axis.apache.org/axis/java/
BuildArch: noarch

Source0: %name-%version.tar.gz
Source1: xmlrpc-MANIFEST.MF
Source2: axis-MANIFEST.MF
Source3: saaj-MANIFEST.MF
Source4: axis-ant-MANIFEST.MF
Patch0001: 0001-axis-java16.patch
Patch0002: 0002-axis-manifest.patch
Patch0003: 0003-axis-CVE-2012-5784.patch
Patch0004: 0004-axis-xml-commons-apis.patch
Patch0005: 0005-axis-xmlbeans-factory-types.patch
Patch0006: 0006-axis-javadoc-compiled-api.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: rpm-build-java
BuildRequires: javapackages-local
BuildRequires: java-1.8.0-openjdk-devel
BuildRequires: java-21-openjdk-headless
BuildRequires: ant
BuildRequires: mvn(bsf:bsf)
BuildRequires: mvn(ch.qos.reload4j:reload4j)
BuildRequires: mvn(com.sun.activation:jakarta.activation:1.2.2)
BuildRequires: mvn(com.sun.mail:javax.mail)
BuildRequires: mvn(commons-discovery:commons-discovery)
BuildRequires: mvn(commons-httpclient:commons-httpclient)
BuildRequires: mvn(commons-logging:commons-logging)
BuildRequires: mvn(commons-net:commons-net)
BuildRequires: mvn(javax.jms:jms)
BuildRequires: mvn(javax.servlet:javax.servlet-api)
BuildRequires: mvn(org.apache.logging.log4j:log4j-api)
BuildRequires: mvn(org.apache.xmlbeans:xmlbeans)
BuildRequires: mvn(wsdl4j:wsdl4j)

Requires: mvn(bsf:bsf)
Requires: mvn(ch.qos.reload4j:reload4j)
Requires: mvn(com.sun.activation:jakarta.activation:1.2.2)
Requires: mvn(com.sun.mail:javax.mail)
Requires: mvn(commons-discovery:commons-discovery)
Requires: mvn(commons-httpclient:commons-httpclient)
Requires: mvn(commons-logging:commons-logging)
Requires: mvn(commons-net:commons-net)
Requires: mvn(javax.jms:jms)
Requires: mvn(javax.servlet:javax.servlet-api)
Requires: mvn(org.apache.xmlbeans:xmlbeans)
Requires: mvn(wsdl4j:wsdl4j)

Provides: javax.xml.rpc

%description
Axis is a SOAP engine with Java APIs for service requests, message
processing, deployment and WSDL-based Java binding generation.

%package javadoc
Summary: Apache Axis API documentation
Group: Development/Java

%description javadoc
API documentation for Apache Axis.

%package manual
Summary: Apache Axis documentation
Group: Development/Documentation

%description manual
Reference documentation and usage guides for Apache Axis.

%prep
%setup -q
ln -s %_javadocdir/%name docs/apiDocs
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
cp %SOURCE1 %SOURCE2 %SOURCE3 .
find . -type f \( -name '*.jar' -o -name '*.zip' -o -name '*.class' \) -delete
# The upstream sources use Latin-1. Prefer the XML parser supplied by Java.
sed -i '/<javac /a\          encoding="ISO-8859-1"' build.xml tools/build.xml
sed -i '/javax\.xml\.parsers\./d' axis.properties xmls/properties.xml xmls/targets.xml

%build
stage_jar()
{
    jar=$(JAVA_HOME=%_jvmdir/jre-21-openjdk JAVACMD=%_jvmdir/jre-21-openjdk/bin/java xmvn-resolve "$2")
    test -r "$jar"
    ln -s "$jar" "lib/$1.jar"
}
stage_jar bsf bsf:bsf
stage_jar log4j-1.2.8 ch.qos.reload4j:reload4j
stage_jar activation com.sun.activation:jakarta.activation:jar::1.2.2
stage_jar mailapi com.sun.mail:javax.mail
stage_jar commons-discovery-0.2 commons-discovery:commons-discovery
stage_jar commons-httpclient-3.0-rc2 commons-httpclient:commons-httpclient
stage_jar commons-logging-1.0.4 commons-logging:commons-logging
stage_jar commons-net commons-net:commons-net
stage_jar jms javax.jms:jms
stage_jar servlet javax.servlet:javax.servlet-api
stage_jar wsdl4j-1.5.1 wsdl4j:wsdl4j
stage_jar xmlbeans org.apache.xmlbeans:xmlbeans
stage_jar log4j-api org.apache.logging.log4j:log4j-api

# The public org.apache.axis.enum package requires a compiler that accepts
# source level 1.4. Its three compatibility classes remain part of the ABI.
jdk8=$(rpm -ql java-1.8.0-openjdk-devel | sed -n 's|/bin/javac$||p')
test -x "$jdk8/bin/javac"
JAVA_HOME="$jdk8" ant -Dsource=1.4 -Dtarget=1.4 compile javadocs
JAVA_HOME="$jdk8" ant -f tools/build.xml -Dsource=1.4 -Dtarget=1.4 compile
"$jdk8/bin/jar" ufm build/lib/axis-ant.jar %SOURCE4

%install
export JAVA_HOME=%_jvmdir/jre-21-openjdk
export JAVACMD="$JAVA_HOME/bin/java"
for pair in axis:axis axis-ant:axis-ant axis-jaxrpc:jaxrpc axis-saaj:saaj \
            axis-schema:axis-schema; do
    artifact=${pair%%:*}
    jar=${pair#*:}
    %mvn_artifact "org.apache.axis:$artifact:%version" "build/lib/$jar.jar"
    %mvn_alias "org.apache.axis:$artifact" "axis:$artifact"
    case "$jar" in
        axis|jaxrpc) %mvn_file ":$artifact" "%name/$jar" "javax.xml.rpc/$jar" ;;
        *) %mvn_file ":$artifact" "%name/$jar" ;;
    esac
done
%mvn_install -J build/javadocs

# Preserve the legacy JAX-RPC classpath using the installed Maven providers.
rpcdir=%buildroot%_javadir/javax.xml.rpc
install -d "$rpcdir"
ln -s "$(readlink lib/commons-discovery-0.2.jar)" "$rpcdir/apache-commons-discovery.jar"
ln -s "$(readlink lib/commons-logging-1.0.4.jar)" "$rpcdir/apache-commons-logging.jar"
ln -s "$(readlink lib/commons-httpclient-3.0-rc2.jar)" "$rpcdir/jakarta-commons-httpclient.jar"
ln -s "$(readlink lib/mailapi.jar)" "$rpcdir/javax.mailjavax.mail.jar"
ln -s %_javadir/javax.wsdl/qname.jar "$rpcdir/javax.wsdlqname.jar"
ln -s "$(readlink lib/wsdl4j-1.5.1.jar)" "$rpcdir/javax.wsdlwsdl4j.jar"
ln -s "$(readlink lib/log4j-1.2.8.jar)" "$rpcdir/log4j-1.jar"

%files -f .mfiles
%doc LICENSE NOTICE README release-notes.html changelog.html
%_javadir/javax.xml.rpc/*-commons-*.jar
%_javadir/javax.xml.rpc/javax.mailjavax.mail.jar
%_javadir/javax.xml.rpc/javax.wsdlqname.jar
%_javadir/javax.xml.rpc/javax.wsdlwsdl4j.jar
%_javadir/javax.xml.rpc/log4j-1.jar

%files javadoc -f .mfiles-javadoc

%files manual
%doc --no-dereference docs/*

%changelog
* Tue Dec 01 2026 Ivan Khanas <xeno@altlinux.org> 0:1.4-alt5
- Restore the Axis libraries from the Apache release with system dependencies.

* Thu Nov 09 2017 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt4_35jpp8
- fc27 update

* Tue Oct 17 2017 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt4_32jpp8
- new jpp release

* Fri Dec 16 2016 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt4_29jpp8
- new fc release

* Tue Nov 22 2016 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt4_28jpp8
- new fc release

* Thu Feb 11 2016 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt4_27jpp8
- added osgi provides

* Tue Feb 02 2016 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt3_27jpp8
- new version

* Wed Jul 09 2014 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt3_20jpp7
- converted from JPackage by jppimport script

* Mon Jan 16 2012 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt3_6jpp6
- new jpp relase

* Fri Sep 02 2011 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt3_5jpp6
- new jpp release

* Wed May 19 2010 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt3_4jpp5
- selected java5 compiler explicitly

* Mon Mar 30 2009 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt2_4jpp5
- new jpp release

* Mon Feb 23 2009 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt2_2jpp5
- fixed build

* Tue Oct 30 2007 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt2_2jpp1.7
- removed jaf conflict

* Wed Aug 08 2007 Igor Vlasenko <viy@altlinux.ru> 0:1.4-alt1_2jpp1.7
- updated to new jpackage version

* Mon Jul 04 2005 Vladimir Lettiev <crux@altlinux.ru> 1.2.1-alt1
- 1.2.1
- changed dependency: jakarta-oro -> jakarta-regexp
- changed rpmgroup of packages with documentation

* Sun Mar 27 2005 Vladimir Lettiev <crux@altlinux.ru> 1.2-alt0.2
- rpm-build-java macroces
- version from cvs 20050327

* Tue Sep 21 2004 Vladimir Lettiev <crux@altlinux.ru> 1.2-alt0.1.beta3
- 1.2beta3
- Rebuild for ALT Linux Sisyphus
- spec cleanup

* Fri Aug 20 2004 Ralph Apel <r.apel at r-apel.de>  0:1.1-3jpp
- Build with ant-1.6.2

* Thu Jun 26 2003 Nicolas Mailhot <Nicolas.Mailhot at laPoste.net>  0:1.1-2jpp
- fix javadoc versionning

* Thu Jun 26 2003 Nicolas Mailhot <Nicolas.Mailhot at laPoste.net>  0:1.1-1jpp
- Initial packaging
- no xml security for now since xml-security is not packaged yet
- functional tests not executed yet - seems they need some setup and do not
  run out of the box
- no webapp right now - file layout is too messy if hidden into a war file
  since jpp installs webapps expanded, this matters
