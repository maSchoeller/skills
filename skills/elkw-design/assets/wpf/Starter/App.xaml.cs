using System.Globalization;
using System.Windows;
using System.Windows.Markup;

namespace ElkwApp;

public partial class App : Application
{
    // Kultur VOR dem ersten Fenster setzen (nicht in einer async-Methode), sonst zeigen Bindungen englische Datums-/Zahlformate.
    static App()
    {
        var de = new CultureInfo("de-DE");
        CultureInfo.DefaultThreadCurrentCulture = de;
        CultureInfo.DefaultThreadCurrentUICulture = de;
        FrameworkElement.LanguageProperty.OverrideMetadata(typeof(FrameworkElement),
            new FrameworkPropertyMetadata(XmlLanguage.GetLanguage(de.IetfLanguageTag)));
    }
}
