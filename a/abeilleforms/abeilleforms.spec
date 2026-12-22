%define _unpackaged_files_terminate_build 1

Name: abeilleforms
Version: 20230511
Release: alt1
Summary: Abeille Forms Swing form runtime
License: BSD-3-Clause AND LGPL-2.1-or-later
Group: Development/Java
URL: https://github.com/jeff-tassin/abeilleforms
VCS: https://github.com/jeff-tassin/abeilleforms.git
Source: %name-%version.tar
Patch0: 0001-use-public-jgoodies-layout-api.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: jgoodies-forms
BuildRequires: jgoodies-common
BuildRequires: mvn(org.apache.xmlgraphics:batik-awt-util)
Requires: jgoodies-forms
Requires: jgoodies-common
Requires: mvn(org.apache.xmlgraphics:batik-awt-util)

%description
Java runtime for rendering Swing forms created with the Abeille Forms
Designer.

%prep
%setup -q
%autopatch -p1

%build
CLASSPATH=%_javadir/jgoodies-forms.jar:%_javadir/jgoodies-common.jar:%_javadir/batik/batik-awt-util.jar
mkdir -p build/classes
find src/main/java/com/jeta/forms src/main/java/com/jeta/open -name '*.java' -print | LC_ALL=C sort > build/sources
javac --release 17 -encoding windows-1252 -cp "$CLASSPATH" -d build/classes @build/sources
jar --create --file build/formsrt.jar -C build/classes com/jeta \
    -C src/main/resources com/jeta/forms -C src/main/resources forms

%install
install -Dpm 0644 build/formsrt.jar %buildroot%_javadir/formsrt.jar

%check
cat > build/CheckForms.java <<'JAVA'
import com.jeta.forms.components.panel.FormPanel;
import javax.swing.SwingUtilities;

public class CheckForms {
    public static void main(String[] args) throws Exception {
        SwingUtilities.invokeAndWait(() -> {
            FormPanel panel = new FormPanel("com/jeta/forms/components/colors/colorSelection.jfrm");
            if (panel.getComponentCount() == 0) {
                throw new AssertionError("Form has no components");
            }
        });
    }
}
JAVA
CLASSPATH=%buildroot%_javadir/formsrt.jar:%_javadir/jgoodies-forms.jar:%_javadir/jgoodies-common.jar:%_javadir/batik/batik-awt-util.jar
java -Djava.awt.headless=true -cp "$CLASSPATH" build/CheckForms.java

%files
%doc help/license.html
%_javadir/formsrt.jar

%changelog
* Thu Dec 10 2026 Ivan Khanas <xeno@altlinux.org> 20230511-alt1
- Initial build for ALT.

