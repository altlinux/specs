%define _unpackaged_files_terminate_build 1
%define wrapperdir %_libexecdir/%name

Name: yajsw
Version: 14.01
Release: alt1
Summary: Java application service wrapper
License: Apache-1.1 AND Apache-2.0
Group: System/Servers
URL: https://yajsw.sourceforge.io/
VCS: https://git.code.sf.net/p/yajsw/yajsw
Source0: %name-%version.tar
Source1: system-jar-links.tsv
Patch0: 0001-use-system-java-libraries.patch
Patch1: 0002-yajsw-system-classpath.patch
Patch2: 0003-yajsw-vfs-application-classpath.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-gradle
BuildRequires(pre): rpm-macros-java
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: python3
BuildRequires: abeilleforms
BuildRequires: apache-commons-beanutils
BuildRequires: apache-commons-cli
BuildRequires: apache-commons-codec
BuildRequires: apache-commons-collections4
BuildRequires: apache-commons-configuration2
BuildRequires: apache-commons-io
BuildRequires: apache-commons-lang3
BuildRequires: apache-commons-logging
BuildRequires: apache-commons-net
BuildRequires: apache-commons-text
BuildRequires: apache-commons-vfs
BuildRequires: automaton
BuildRequires: batik
BuildRequires: groovy
BuildRequires: hppc
BuildRequires: httpcomponents-client5
BuildRequires: httpcomponents-core5
BuildRequires: httpcomponents-core5-h2
BuildRequires: jgoodies-common
BuildRequires: jgoodies-forms
BuildRequires: jna
BuildRequires: joda-time
BuildRequires: netty
BuildRequires: permit-reflect
BuildRequires: prevayler-core
BuildRequires: prevayler-factory
BuildRequires: slf4j2
BuildRequires: slf4j2-simple
BuildRequires: velocity
BuildRequires: yacron4j
Requires: java-21-openjdk
Requires: abeilleforms
Requires: apache-commons-beanutils
Requires: apache-commons-cli
Requires: apache-commons-codec
Requires: apache-commons-collections4
Requires: apache-commons-configuration2
Requires: apache-commons-io
Requires: apache-commons-lang3
Requires: apache-commons-logging
Requires: apache-commons-net
Requires: apache-commons-text
Requires: apache-commons-vfs
Requires: automaton
Requires: batik
Requires: groovy
Requires: hppc
Requires: httpcomponents-client5
Requires: httpcomponents-core5
Requires: httpcomponents-core5-h2
Requires: jgoodies-common
Requires: jgoodies-forms
Requires: jna
Requires: joda-time
Requires: netty
Requires: permit-reflect
Requires: prevayler-core
Requires: prevayler-factory
Requires: slf4j2
Requires: slf4j2-simple
Requires: velocity
Requires: yacron4j

%description
Yet Another Java Service Wrapper launches Java applications in a console
or as an operating-system service and monitors the application process.

%prep
%setup -q
%autopatch -p1

%build
%__gradle -p build/gradle %_xgradleflags --no-daemon \
    -Dorg.gradle.java.home=%_prefix/lib/jvm/java-21-openjdk \
    -PsystemJavaDir=%_javadir \
    :wrapper:jar :wrapper-app:jar :ahessian:jar :hessian4:jar :groovy-patch:jar

%install
root=%buildroot%wrapperdir
install -Dm0644 build/gradle/wrapper/build/libs/wrapper.jar "$root/wrapper.jar"
install -Dm0644 build/gradle/wrapper-app/build/libs/wrapperApp.jar "$root/wrapperApp.jar"
install -Dm0644 build/gradle/ahessian/build/libs/ahessian.jar "$root/lib/core/yajsw/ahessian.jar"
install -Dm0644 build/gradle/hessian4/build/libs/hessian4.jar "$root/lib/extended/yajsw/hessian4.jar"
install -Dm0644 build/gradle/groovy-patch/build/libs/groovy-patch.jar "$root/lib/extended/groovy/groovy-patch.jar"
install -Dm0644 -t "$root/templates" templates/*.vm
while IFS=$'\t' read -r link jar; do
    test -f "%_javadir/$jar"
    install -d "$(dirname "$root/$link")"
    ln -s "%_javadir/$jar" "$root/$link"
done < %SOURCE1
install -d %buildroot%_bindir
cat > %buildroot%_bindir/%name <<'SH'
#!/bin/sh
exec java -jar %wrapperdir/wrapper.jar "$@"
SH
chmod 0755 %buildroot%_bindir/%name
sed -n '2,/^ \* IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE[.]$/p' \
    src/hessian/src/main/java/com/caucho/hessian4/io/HessianInput.java \
    | sed 's/^ \* *//' > HESSIAN-LICENSE
grep -Fq 'The Apache Software License, Version 1.1' HESSIAN-LICENSE

%check
python3 - "%buildroot%wrapperdir" <<'PYTHON'
from pathlib import Path
import sys
import zipfile

root = Path(sys.argv[1])
dependencies = set()
own = []
for artifact in root.rglob("*.jar"):
    if artifact.is_symlink():
        with zipfile.ZipFile(artifact) as jar:
            dependencies.update(name for name in jar.namelist()
                                if name.endswith(".class") and not name.startswith("META-INF/"))
    else:
        own.append(artifact)
for artifact in own:
    with zipfile.ZipFile(artifact) as jar:
        copies = sorted(dependencies.intersection(jar.namelist()))
        if copies:
            raise SystemExit(f"{artifact} duplicates system Java classes: {copies}")
print("ALT QA: no duplicate system classes in YAJSW jars")
PYTHON

%files
%doc LICENSE.txt HESSIAN-LICENSE
%_bindir/%name
%wrapperdir

%changelog
* Thu Dec 10 2026 Ivan Khanas <xeno@altlinux.org> 14.01-alt1
- Initial build for ALT.

