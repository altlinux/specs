%define _unpackaged_files_terminate_build 1
%define ghidra_dir %_libexecdir/%name

# The mirror indices can omit aliases for these system JARs.
%filter_from_requires /^\/usr\/share\/java\/flatlaf[.]jar$/d
%filter_from_requires /^\/usr\/share\/java\/jna[.]jar$/d
%filter_from_requires /^\/usr\/share\/java\/aqute-bnd\/aQute[.]libg[.]jar$/d
%filter_from_requires /^\/usr\/share\/java\/aqute-bnd\/biz[.]aQute[.]bnd[.]annotation[.]jar$/d

# PyGhidra imports these Java namespaces through JPype.
%filter_from_requires /^python3(docking[.]/d
%filter_from_requires /^python3(generic[.]/d
%filter_from_requires /^python3(ghidra[.]/d
%filter_from_requires /^python3(java[.]/d

Name: ghidra
Version: 12.2
Release: alt1

Summary: Software reverse engineering suite
License: Apache-2.0 AND GPL-3.0-or-later AND LGPL-2.1-only AND LGPL-3.0-only AND CC-BY-2.5
Group: Development/Tools
URL: https://ghidra-sre.org/
VCS: https://github.com/NationalSecurityAgency/ghidra.git

Source: %name-%version.tar
Source1: %name-fid-%version.tar.gz
Source2: system-jar-links.py
Source3: dbgmodel.tlb
Source4: %name.desktop
Patch0: 0001-Use-the-maintained-Smali-3.0.10-APIs.patch
Patch1: 0002-Port-Swing-animations-to-Timing-Framework-7.4.3.patch
Patch2: 0004-Support-system-Protobuf-in-distribution-builds.patch
Patch3: 0005-Use-Jython-2.7.5-and-its-system-Java-dependencies.patch
Patch4: 0006-Use-the-system-Tomcat-DBCP-package-in-BSim.patch
Patch5: 0007-Use-current-Android-graph-SARIF-and-MSV-dependencies.patch
Patch6: 0008-apache-felix-8.patch
Patch7: 0009-resolved-runtime-artifacts.patch
Patch8: 0010-system-library-licenses.patch
Patch9: 0011-system-gnu-demangler.patch
Patch10: 0012-system-pyghidra.patch
Patch11: 0013-current-hfsexplorer-and-system-7zip.patch
Patch12: 0014-prefer-verified-dmg-container.patch
Patch13: 0015-port-extension-to-lisa-1.0.patch
Patch14: 0016-use-system-slf4j2.patch
Patch15: 0017-install-lisa-as-system-module.patch
Patch16: 0018-match-dmg-layout-to-sbom.patch
Patch17: 0019-use-system-yajsw-for-the-server.patch

ExclusiveArch: x86_64 aarch64
# Private Ghidra scripts use Python 3 or Jython within their own host.
AutoReqProv: yes,nopython
Requires: java-25-openjdk-devel
Requires: fonts-ttf-dejavu
Requires: 7-zip
Requires: hfsexplorer >= 2026.4.9
Requires: mvn(io.github.lisa-analyzer:lisa-sdk) >= 1.0
Requires: lisa-html >= 1.0
Requires: mvn(org.slf4j:slf4j-api:2)
Requires: mvn(biz.aQute.bnd:aQute.libg)
Requires: mvn(biz.aQute.bnd:biz.aQute.bnd.annotation)
Requires: mvn(com.formdev:flatlaf) >= 3.7.1
Requires: mvn(net.java.dev.jna:jna) >= 5.19.1

BuildRequires(pre): rpm-macros-gradle
BuildRequires(pre): rpm-macros-java
BuildRequires(pre): rpm-build-pyproject
BuildRequires: axmlprinter2
BuildRequires: binutils
BuildRequires: bison
BuildRequires: flex
BuildRequires: fonts-ttf-dejavu
BuildRequires: hfsexplorer
BuildRequires: gcc-c++
BuildRequires: java-25-openjdk-devel
BuildRequires: lzfse
BuildRequires: make
BuildRequires: protobuf-compiler
# The upstream Gradle tasks build several wheels with pip.
BuildRequires: python3-module-pip
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: xgradle
BuildRequires: z3-java
BuildRequires: zlib-devel
BuildRequires: mvn(biz.aQute.bnd:aQute.libg)
BuildRequires: mvn(biz.aQute.bnd:biz.aQute.bnd.annotation)
BuildRequires: mvn(biz.aQute.bnd:biz.aQute.bnd.util)
BuildRequires: mvn(biz.aQute.bnd:biz.aQute.bndlib)
BuildRequires: mvn(com.android.tools.smali:smali-baksmali)
BuildRequires: mvn(com.android.tools.smali:smali-dexlib2)
BuildRequires: mvn(com.android.tools.smali:smali-util)
BuildRequires: mvn(com.contrastsecurity:java-sarif)
BuildRequires: mvn(com.formdev:flatlaf)
BuildRequires: mvn(com.github.rotty3000:phidias)
BuildRequires: mvn(com.github.tomnelson:jungrapht-layout)
BuildRequires: mvn(com.github.tomnelson:jungrapht-visualization)
BuildRequires: mvn(com.google.code.gson:gson)
BuildRequires: mvn(com.google.guava:failureaccess)
BuildRequires: mvn(com.google.guava:guava)
BuildRequires: jspecify
BuildRequires: j2objc-annotations
BuildRequires: mvn(com.google.protobuf:protobuf-java)
BuildRequires: mvn(com.h2database:h2)
BuildRequires: mvn(com.oracle.labs.olcut:olcut-config-protobuf)
BuildRequires: mvn(com.oracle.labs.olcut:olcut-core)
BuildRequires: mvn(commons-codec:commons-codec)
BuildRequires: mvn(commons-io:commons-io)
BuildRequires: mvn(commons-logging:commons-logging)
BuildRequires: mvn(de.femtopedia.dex2jar:dex-ir)
BuildRequires: mvn(de.femtopedia.dex2jar:dex-reader)
BuildRequires: mvn(de.femtopedia.dex2jar:dex-reader-api)
BuildRequires: mvn(de.femtopedia.dex2jar:dex-translator)
BuildRequires: mvn(isorelax:isorelax)
BuildRequires: mvn(javax.help:javahelp)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(net.java.dev.javacc:javacc)
BuildRequires: mvn(net.java.dev.jna:jna)
BuildRequires: mvn(net.java.dev.jna:jna-platform)
BuildRequires: mvn(net.java.dev.msv:msv-core)
BuildRequires: mvn(net.java.dev.msv:xsdlib)
BuildRequires: mvn(net.lingala.zip4j:zip4j)
BuildRequires: mvn(net.sf.jung:jung-algorithms)
BuildRequires: mvn(net.sf.jung:jung-api)
BuildRequires: mvn(net.sf.jung:jung-graph-impl)
BuildRequires: mvn(net.sf.jung:jung-visualization)
BuildRequires: mvn(org.antlr:ST4)
BuildRequires: mvn(org.antlr:antlr)
BuildRequires: mvn(org.antlr:antlr-runtime)
BuildRequires: mvn(org.apache.commons:commons-collections4)
BuildRequires: mvn(org.apache.commons:commons-compress)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.apache.commons:commons-pool2)
BuildRequires: mvn(org.apache.commons:commons-text)
BuildRequires: mvn(org.apache.felix:org.apache.felix.framework)
BuildRequires: mvn(org.apache.logging.log4j:log4j-api)
BuildRequires: mvn(org.apache.logging.log4j:log4j-core)
BuildRequires: mvn(org.apache.tomcat:tomcat-dbcp)
BuildRequires: mvn(org.bidib.net.java.timingframework:timingframework-core)
BuildRequires: mvn(org.bidib.net.java.timingframework:timingframework-swing)
BuildRequires: mvn(org.bouncycastle:bcpkix-jdk18on)
BuildRequires: mvn(org.bouncycastle:bcprov-jdk18on)
BuildRequires: mvn(org.bouncycastle:bcutil-jdk18on)
BuildRequires: mvn(org.commonmark:commonmark)
BuildRequires: mvn(org.commonmark:commonmark-ext-footnotes)
BuildRequires: mvn(org.commonmark:commonmark-ext-gfm-tables)
BuildRequires: mvn(org.commonmark:commonmark-ext-heading-anchor)
BuildRequires: mvn(org.eclipse.lsp4j:org.eclipse.lsp4j)
BuildRequires: mvn(org.eclipse.lsp4j:org.eclipse.lsp4j.debug)
BuildRequires: mvn(org.eclipse.lsp4j:org.eclipse.lsp4j.jsonrpc)
BuildRequires: mvn(org.eclipse.lsp4j:org.eclipse.lsp4j.jsonrpc.debug)
BuildRequires: mvn(org.hamcrest:hamcrest)
BuildRequires: mvn(org.jacoco:org.jacoco.agent)
BuildRequires: mvn(org.jacoco:org.jacoco.ant)
BuildRequires: mvn(org.jdom:jdom2)
BuildRequires: mvn(org.jgrapht:jgrapht-core)
BuildRequires: mvn(org.jgrapht:jgrapht-io)
BuildRequires: mvn(org.jheaps:jheaps)
BuildRequires: mvn(org.osgi:org.osgi.util.promise)
BuildRequires: mvn(org.ow2.asm:asm)
BuildRequires: mvn(org.ow2.asm:asm-analysis)
BuildRequires: mvn(org.ow2.asm:asm-commons)
BuildRequires: mvn(org.ow2.asm:asm-tree)
BuildRequires: mvn(org.ow2.asm:asm-util)
BuildRequires: mvn(org.postgresql:postgresql)
BuildRequires: mvn(org.python:jython-slim)
BuildRequires: mvn(org.slf4j:slf4j-api:2)
BuildRequires: mvn(io.github.lisa-analyzer:lisa-analyses)
BuildRequires: mvn(io.github.lisa-analyzer:lisa-program)
BuildRequires: mvn(io.github.lisa-analyzer:lisa-sdk)
BuildRequires: mvn(org.tribuo:tribuo-classification-core)
BuildRequires: mvn(org.tribuo:tribuo-classification-tree)
BuildRequires: mvn(org.tribuo:tribuo-common-tree)
BuildRequires: mvn(org.tribuo:tribuo-core)
BuildRequires: mvn(org.tribuo:tribuo-data)
BuildRequires: mvn(org.tribuo:tribuo-math)
BuildRequires: mvn(org.tribuo:tribuo-util-onnx)
BuildRequires: mvn(org.tukaani:xz)
BuildRequires: relaxngDatatype2011.1
BuildRequires: mvn(xmlpull:xmlpull)

%description
Ghidra provides disassembly, decompilation, graphing and scripting tools
for analyzing compiled programs. It includes a graphical environment
and headless analysis tools.

%package server
Summary: Shared project repository server for Ghidra
Group: Development/Tools
Requires: %name = %EVR
Requires: yajsw >= 14.01
Requires: jspecify
Requires: j2objc-annotations

%description server
Ghidra Server hosts repositories for shared Ghidra projects. This package
provides the server, administration tools and the YAJSW service launcher.

%package -n python3-module-pyghidra
Summary: Python interface to Ghidra
Group: Development/Python3
AutoReqProv: yes,nopython
Requires: %name = %EVR
Requires: python3-module-jpype >= 1.8.1
Requires: python3-module-packaging
Requires: python3-module-typing_extensions >= 4.16

%description -n python3-module-pyghidra
PyGhidra runs Ghidra in CPython through the system JPype module.

%prep
%setup
%autopatch -p1
# The distro bndlib splits these modules out of the main JAR.
sed -i '/^[[:space:]]*api (.*:biz[.]aQute[.]bndlib:/a\	runtimeOnly "biz.aQute.bnd:aQute.libg:6.3.1"\
	runtimeOnly "biz.aQute.bnd:biz.aQute.bnd.annotation:6.3.1"' Ghidra/Features/Base/build.gradle
printf '%%s\n' \
    'MODULE FILE LICENSE: lib/aQute.libg-6.3.1.jar Apache License 2.0' \
    'MODULE FILE LICENSE: lib/biz.aQute.bnd.annotation-6.3.1.jar Apache License 2.0' \
    >> Ghidra/Features/Base/Module.manifest
sed -i '/net.java.dev.msv:xsdlib:2022.7/a\	api "com.github.relaxng:relaxngDatatype:2011.1"' Ghidra/Framework/SoftwareModeling/build.gradle
# Runtime tools are provided by binutils and lzfse.
mv GPL/DemanglerGnu .native-demangler-unused
sed -i '/^apply from: "buildNatives[.]gradle"$/d' Ghidra/Features/FileFormats/build.gradle
# The distribution uses system Gradle for optional native and extension builds.
printf '%%s\n' '#!/bin/sh' 'exec gradle "$@"' > gradlew
rm -f gradlew.bat
mkdir -p dependencies/{flatRepo,Debugger-agent-dbgeng,Debugger-rmi-trace}
install -m 0644 %SOURCE3 dependencies/Debugger-agent-dbgeng/dbgmodel.tlb
tar -xzf %SOURCE1 -C dependencies
# Use the installed Python build backend for the offline wheel builds.
sed -i 's/"--no-index",/"--no-index", "--no-build-isolation",/' gradle/{hasPythonPackage.gradle,root/distribution.gradle}
ln -s %_javadir/AXMLPrinter2.jar %_javadir/com.microsoft.z3.jar dependencies/flatRepo/
sed -i 's/^application.release.name=DEV$/application.release.name=PUBLIC/' Ghidra/application.properties
# Use the system service wrapper in the server subpackage.
sed -i '/^[[:space:]]*with yajswCopySpec$/d' Ghidra/Features/GhidraServer/build.gradle

%build
# The SBOM task reads JAR entries with non-ASCII names.
export LC_ALL=C.UTF-8
%__gradle buildNatives assembleAll %_xgradleflags --no-daemon \
    -Pghidra.protoc.path=%_bindir/protoc -Pghidra.hfsExplorerDir=%_javadir \
    --max-workers=4

%install
app=%buildroot%ghidra_dir
mkdir -p "$app" %buildroot%_bindir
set -- build/dist/ghidra_%{version}_PUBLIC*
test "$#" = 1
test -x "$1/ghidraRun"
cp -a "$1/." "$app/"

# The training samples are foreign ELF files supplied as analysis data.
exercises="$app/docs/GhidraClass/ExerciseFiles"
tar --sort=name -czf "$exercises/Advanced.tar.gz" -C "$exercises" Advanced
rm -r "$exercises/Advanced"
%__python3 %SOURCE2 "$app" %_javadir %_prefix/lib/java
ln -s %ghidra_dir/ghidraRun %buildroot%_bindir/%name
install -Dm0644 %SOURCE4 %buildroot%_desktopdir/%name.desktop
install -Dm0644 \
    Ghidra/Framework/Gui/src/main/resources/images/GhidraIcon128.png \
    %buildroot%_iconsdir/hicolor/128x128/apps/%name.png

%ifarch aarch64
native=linux_arm_64
%else
native=linux_x86_64
%endif
mkdir -p "$app/Ghidra/Features/"{GnuDemangler,FileFormats}"/os/$native"
ln -s %_bindir/c++filt "$app/Ghidra/Features/GnuDemangler/os/$native/demangler_gnu_v2_41"
ln -s %_bindir/lzfse "$app/Ghidra/Features/FileFormats/os/$native/lzfse"
# Keep the original module layout for LaunchSupport and the service classpath.
# The generated classpath names two Guava annotation dependencies that
# the distribution leaves in the system Java directory.
sed -Ei \
    -e 's@=\$\{ghidra_home\}/.*/jspecify-[^/]+\.jar$@=%_javadir/jspecify/jspecify.jar@' \
    -e 's@=\$\{ghidra_home\}/.*/j2objc-annotations-[^/]+\.jar$@=%_javadir/j2objc-annotations.jar@' \
    "$app/Ghidra/Features/GhidraServer/data/classpath.frag"
rm -f "$app/server/"*.bat
install -d %buildroot%_sysconfdir/%name \
    %buildroot%_localstatedir/%name-server/repositories \
    %buildroot%_logdir/%name-server
mv "$app/server/server.conf" %buildroot%_sysconfdir/%name/server.conf
ln -s %_sysconfdir/%name/server.conf "$app/server/server.conf"
ln -s %ghidra_dir/server/ghidraSvr %buildroot%_bindir/%name-server
ln -s %ghidra_dir/server/svrAdmin %buildroot%_bindir/%name-server-admin
# The image entrypoint depends on the YAJSW service and a container-local venv.
rm -rf "$app/docker" "$app/Ghidra/Features/PyGhidra/pypkg"
set -- Ghidra/Features/PyGhidra/build/pypkg/dist/pyghidra-*.whl
test "$#" = 1
# The subpackage follows Ghidra's architecture.
%pyproject_install --platlib "$1"

%check
app=%buildroot%ghidra_dir
test ! -e "$app/GPL/DMG/lib/DMG.jar"
test -L "$app/GPL/DMG/data/lib/hfsx.jar"
test -L "$app/GPL/DMG/data/lib/csframework.jar"
set -- "$app/Ghidra/Extensions/Lisa/lib"/lisa-sdk-*.jar
test "$#" = 1
test -L "$1"

test -x "$app/server/ghidraSvr"
test -f "$app/Ghidra/Features/GhidraServer/lib/GhidraServer.jar"
frag="$app/Ghidra/Features/GhidraServer/data/classpath.frag"
grep -Eq '^wrapper[.]java[.]classpath[.][0-9]+=\$\{ghidra_home\}/.*GhidraServer[.]jar$' "$frag"
while IFS='=' read -r key entry; do
    test -n "$key" || continue
    case "$entry" in
        '${ghidra_home}'/*) test -f "$app/${entry#*/}" ;;
        %_javadir/*) test -f "$entry" ;;
        *) printf 'Unexpected server classpath entry: %%s\n' "$entry" >&2; exit 1 ;;
    esac
done < "$frag"
bash -n "$app/server/ghidraSvr"
bash -n "$app/server/svrAdmin"
qa=$(mktemp -d "$PWD/headless-check.XXXXXX")
printf 'int main(void) { return 0; }\n' > "$qa/simple.c"
gcc -O0 -o "$qa/simple" "$qa/simple.c"
timeout 120 "$app/support/analyzeHeadless" "$qa" alt-test \
    -import "$qa/simple" -analysisTimeoutPerFile 30 -deleteProject > "$qa/headless.log" 2>&1 ||
    { cat "$qa/headless.log"; exit 1; }
grep -F 'REPORT: Import succeeded' "$qa/headless.log"
grep -F 'REPORT: Analysis succeeded for file:' "$qa/headless.log"

%files
%_bindir/%name
%_desktopdir/%name.desktop
%_iconsdir/hicolor/128x128/apps/%name.png
%ghidra_dir
%exclude %ghidra_dir/support/pyghidraRun
%exclude %ghidra_dir/server
%exclude %ghidra_dir/Ghidra/Features/GhidraServer
%exclude %ghidra_dir/Ghidra/Features/PyGhidra/support/pyghidra_launcher.py

%files server
%_bindir/%name-server
%_bindir/%name-server-admin
%ghidra_dir/server
%ghidra_dir/Ghidra/Features/GhidraServer
%dir %_sysconfdir/%name
%config(noreplace) %_sysconfdir/%name/server.conf
%dir %attr(0750,root,root) %_localstatedir/%name-server
%dir %attr(0750,root,root) %_localstatedir/%name-server/repositories
%dir %attr(0750,root,root) %_logdir/%name-server

%files -n python3-module-pyghidra
%_bindir/pyghidra
%_bindir/pyghidraw
%python3_sitelibdir/pyghidra/
%python3_sitelibdir/pyghidra-*.dist-info/
%ghidra_dir/support/pyghidraRun
%ghidra_dir/Ghidra/Features/PyGhidra/support/pyghidra_launcher.py

%changelog
* Thu Dec 10 2026 Ivan Khanas <xeno@altlinux.org> 12.2-alt1
- Initial build for ALT.
