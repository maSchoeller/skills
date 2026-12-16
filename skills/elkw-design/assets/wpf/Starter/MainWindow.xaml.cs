using System.Windows;

namespace ElkwApp;

public partial class MainWindow : Window
{
    public MainWindow() => InitializeComponent();

    /// <summary>Rückfrage über dem Fenster: Overlay einblenden, Dialog modal, danach Fokus zurück zum Auslöser.</summary>
    public bool Confirm(string title, string text, string confirmText, IInputElement? returnFocus = null)
    {
        DialogOverlay.Visibility = Visibility.Visible;
        try { return new Views.ConfirmDialog(title, text, confirmText) { Owner = this }.ShowDialog() == true; }
        finally { DialogOverlay.Visibility = Visibility.Collapsed; returnFocus?.Focus(); }
    }
}
