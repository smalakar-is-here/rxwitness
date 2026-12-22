// CCDriver: starts CupCarbon 8.3 in this JVM and exposes a tiny line-based control
// socket on 127.0.0.1:<port> so simulations can be built/run/snapshotted without mouse clicks.
// Protocol: one command per line; reply text is terminated by a line "<<END>>".
import java.io.*;
import java.lang.reflect.*;
import java.net.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicReference;
import javafx.application.Platform;
import javafx.scene.Node;
import javafx.scene.Parent;
import javafx.scene.Scene;
import javafx.scene.control.TextArea;
import javafx.scene.control.TextInputControl;
import javafx.scene.image.PixelReader;
import javafx.scene.image.WritableImage;
import javafx.stage.Stage;
import javafx.stage.Window;

public class CCDriver {
    static Object console;
    static PrintStream logOut;

    public static void main(String[] args) throws Exception {
        int port = args.length > 0 ? Integer.parseInt(args[0]) : 47123;
        String logFile = args.length > 1 ? args[1] : "ccdriver_stdout.log";
        logOut = new PrintStream(new FileOutputStream(logFile, true), true, "UTF-8");
        Thread app = new Thread(() -> {
            try { Class.forName("cupcarbon.CupCarbon").getMethod("main", String[].class).invoke(null, (Object) new String[0]); }
            catch (Throwable t) { t.printStackTrace(logOut); }
        }, "cupcarbon-main");
        app.start();
        Field fc = Class.forName("cupcarbon.CupCarbonApp").getField("cupCarbonController");
        for (int i = 0; i < 600 && fc.get(null) == null; i++) Thread.sleep(200);
        Thread.sleep(3000);
        installTee();
        ServerSocket ss = new ServerSocket(port, 5, InetAddress.getLoopbackAddress());
        logOut.println("[CCDriver] listening on " + port);
        while (true) {
            try (Socket s = ss.accept()) {
                BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream(), StandardCharsets.UTF_8));
                PrintWriter out = new PrintWriter(new OutputStreamWriter(s.getOutputStream(), StandardCharsets.UTF_8), true);
                String line;
                while ((line = in.readLine()) != null) {
                    line = line.trim();
                    if (line.isEmpty()) continue;
                    String r;
                    try { r = handle(line); } catch (Throwable t) { StringWriter sw = new StringWriter(); t.printStackTrace(new PrintWriter(sw)); r = "ERR " + sw; }
                    out.println(r == null ? "" : r);
                    out.println("<<END>>");
                    if (line.equals("quit")) { Thread.sleep(300); System.exit(0); }
                }
            } catch (Throwable t) { t.printStackTrace(logOut); }
        }
    }

    // Tee whatever System.out/err currently is (CupCarbon's console stream) into our log file.
    static void installTee() {
        final PrintStream o = System.out, e = System.err;
        System.setOut(new PrintStream(new TeeStream(o, logOut), true));
        System.setErr(new PrintStream(new TeeStream(e, logOut), true));
    }
    static class TeeStream extends OutputStream {
        final OutputStream a, b; TeeStream(OutputStream a, OutputStream b) { this.a = a; this.b = b; }
        public void write(int c) throws IOException { a.write(c); b.write(c); }
        public void write(byte[] buf, int off, int len) throws IOException { a.write(buf, off, len); b.write(buf, off, len); }
        public void flush() throws IOException { a.flush(); b.flush(); }
    }

    static <T> T fx(Callable<T> c) throws Exception {
        if (Platform.isFxApplicationThread()) return c.call();
        CompletableFuture<T> f = new CompletableFuture<>();
        Platform.runLater(() -> { try { f.complete(c.call()); } catch (Throwable t) { f.completeExceptionally(t); } });
        return f.get(60, TimeUnit.SECONDS);
    }

    static Object controller() throws Exception { return Class.forName("cupcarbon.CupCarbonApp").getField("cupCarbonController").get(null); }
    static Stage mainStage() throws Exception { return (Stage) Class.forName("cupcarbon.CupCarbonApp").getField("stage").get(null); }

    static String handle(String line) throws Exception {
        String[] p = line.split(" ", 2);
        String c = p[0], a = p.length > 1 ? p[1] : "";
        switch (c) {
            case "ping": return "pong";
            case "sleep": Thread.sleep(Long.parseLong(a)); return "ok";
            case "quit": return "bye";
            case "tee": installTee(); return "ok";
            case "new": { // a = absolute project folder (CupCarbon creates <folder>/<name>.cup)
                File f = new File(a);
                fx(() -> { Class.forName("cupcarbon.CupCarbonController").getMethod("newProjectAction", File.class).invoke(null, f); return null; });
                return "project=" + Class.forName("project.Project").getField("projectPath").get(null) + " | " + Class.forName("project.Project").getField("projectName").get(null);
            }
            case "open": { // a = absolute path of .cup file
                File f = new File(a);
                fx(() -> {
                    Class.forName("project.Project").getMethod("openProject", String.class, String.class).invoke(null, f.getParentFile().toString(), f.getName());
                    mainStage().setTitle("CupCarbon Klaines 8.3 [" + f.getAbsolutePath() + "]");
                    Object ctl = controller();
                    ctl.getClass().getMethod("openProjectLoadParameters").invoke(ctl);
                    return null; });
                return "opened " + Class.forName("project.Project").getField("projectPath").get(null);
            }
            case "cmd": { // CupCarbon command-console language, e.g. "add sensor 48.39 -4.48"
                if (console == null) {
                    console = fx(() -> {
                        Class<?> k = Class.forName("command_console.CupCarbonCmdConsole");
                        Object o = k.getConstructor().newInstance();
                        Field fa = k.getDeclaredField("outputArea"); fa.setAccessible(true); fa.set(o, new TextArea());
                        Field fcmd = k.getDeclaredField("commandField"); fcmd.setAccessible(true); fcmd.set(o, new javafx.scene.control.TextField());
                        return o; });
                }
                Method m = console.getClass().getDeclaredMethod("processCommandWithResult", String.class);
                m.setAccessible(true);
                Object r = m.invoke(console, a);
                return String.valueOf(r);
            }
            case "ctl": { // invoke a no-arg public method of CupCarbonController on the FX thread
                Object ctl = controller();
                return String.valueOf(fx(() -> ctl.getClass().getMethod(a.trim()).invoke(ctl)));
            }
            case "ctlth": { // same, but off the FX thread
                Object ctl = controller();
                return String.valueOf(ctl.getClass().getMethod(a.trim()).invoke(ctl));
            }
            case "static": { // static <class> <method> [stringArgs...] on FX thread
                String[] q = a.split(" ");
                Class<?> k = Class.forName(q[0]);
                Object[] av = Arrays.copyOfRange(q, 2, q.length);
                Class<?>[] at = new Class<?>[av.length]; Arrays.fill(at, String.class);
                Method m = k.getDeclaredMethod(q[1], at); m.setAccessible(true);
                return String.valueOf(fx(() -> m.invoke(null, av)));
            }
            case "getstatic": { String[] q = a.split(" "); Field f = Class.forName(q[0]).getDeclaredField(q[1]); f.setAccessible(true); return String.valueOf(f.get(null)); }
            case "setstatic": { String[] q = a.split(" ", 3); Field f = Class.forName(q[0]).getDeclaredField(q[1]); f.setAccessible(true);
                Class<?> t = f.getType(); Object v = q[2];
                if (t == int.class) v = Integer.parseInt(q[2]); else if (t == double.class) v = Double.parseDouble(q[2]); else if (t == boolean.class) v = Boolean.parseBoolean(q[2]); else if (t == long.class) v = Long.parseLong(q[2]);
                f.set(null, v); return "ok"; }
            case "windows": return fx(() -> { StringBuilder sb = new StringBuilder(); for (Window w : Window.getWindows()) { sb.append(w.getClass().getSimpleName()).append(" | ").append(w instanceof Stage ? ((Stage) w).getTitle() : "").append(" | ").append(w.getX()).append(",").append(w.getY()).append(" ").append(w.getWidth()).append("x").append(w.getHeight()).append(" showing=").append(w.isShowing()).append("\n"); } return sb.toString(); });
            case "texts": return fx(() -> { StringBuilder sb = new StringBuilder(); for (Window w : Window.getWindows()) { if (w.getScene() == null) continue; sb.append("=== WINDOW ").append(w instanceof Stage ? ((Stage) w).getTitle() : "?").append("\n"); collectTexts(w.getScene().getRoot(), sb); } return sb.toString(); });
            case "closepopups": return fx(() -> { StringBuilder sb = new StringBuilder(); for (Window w : new ArrayList<>(Window.getWindows())) { String t = w instanceof Stage ? ((Stage) w).getTitle() : null; if (w == mainStage() || "Console".equals(t)) continue; sb.append("closed ").append(t).append("\n"); w.hide(); } return sb.toString(); });
            case "maximize": return fx(() -> { Stage s = mainStage(); s.setMaximized(true); s.toFront(); return "ok"; });
            case "resize": { String[] q = a.split(" "); return fx(() -> { Stage s = mainStage(); s.setMaximized(false); s.setX(Double.parseDouble(q[0])); s.setY(Double.parseDouble(q[1])); s.setWidth(Double.parseDouble(q[2])); s.setHeight(Double.parseDouble(q[3])); s.toFront(); return "ok"; }); }
            case "front": return fx(() -> { for (Window w : Window.getWindows()) if (w instanceof Stage && w.isShowing()) ((Stage) w).toFront(); mainStage().toFront(); mainStage().requestFocus(); return "ok"; });
            case "snap": { // snap <png> : JavaFX scene snapshot of the main CupCarbon window
                File f = new File(a);
                WritableImage img = fx(() -> mainStage().getScene().snapshot(null));
                save(img, f); return "saved " + f + " " + (int) img.getWidth() + "x" + (int) img.getHeight();
            }
            case "snaphi": { // snaphi <scale> <png> : scaled (higher-resolution) snapshot of the main window
                String[] q = a.split(" ", 2); double sc = Double.parseDouble(q[0]); File f = new File(q[1]);
                WritableImage img = fx(() -> { javafx.scene.SnapshotParameters sp = new javafx.scene.SnapshotParameters(); sp.setTransform(javafx.scene.transform.Transform.scale(sc, sc)); return mainStage().getScene().getRoot().snapshot(sp, null); });
                save(img, f); return "saved " + f + " " + (int) img.getWidth() + "x" + (int) img.getHeight();
            }
            case "snapwin": { // snapwin <titleSubstring>|<png>
                String[] q = a.split("\\|", 2); File f = new File(q[1]);
                WritableImage img = fx(() -> { for (Window w : Window.getWindows()) if (w instanceof Stage && ((Stage) w).getTitle() != null && ((Stage) w).getTitle().contains(q[0]) && w.getScene() != null) return w.getScene().snapshot(null); return null; });
                if (img == null) return "no window matching " + q[0];
                save(img, f); return "saved " + f;
            }
            case "robot": { // robot <png> : OS-level screen grab of the main window bounds
                File f = new File(a);
                double[] b = fx(() -> { Stage s = mainStage(); return new double[]{s.getX(), s.getY(), s.getWidth(), s.getHeight()}; });
                java.awt.Robot r = new java.awt.Robot();
                java.awt.image.BufferedImage bi = r.createScreenCapture(new java.awt.Rectangle((int) b[0], (int) b[1], (int) b[2], (int) b[3]));
                javax.imageio.ImageIO.write(bi, "png", f); return "saved " + f;
            }
            default: return "unknown command " + c;
        }
    }

    static void collectTexts(Node n, StringBuilder sb) {
        if (n instanceof TextInputControl) { String t = ((TextInputControl) n).getText(); if (t != null && !t.isBlank()) sb.append("--- ").append(n.getClass().getSimpleName()).append(" id=").append(n.getId()).append("\n").append(t).append("\n"); }
        if (n instanceof javafx.scene.control.ListView) { sb.append("--- ListView id=").append(n.getId()).append("\n"); for (Object o : ((javafx.scene.control.ListView<?>) n).getItems()) sb.append(o).append("\n"); }
        if (n instanceof Parent) for (Node ch : ((Parent) n).getChildrenUnmodifiable()) collectTexts(ch, sb);
        if (n instanceof javafx.scene.control.ScrollPane && ((javafx.scene.control.ScrollPane) n).getContent() != null) collectTexts(((javafx.scene.control.ScrollPane) n).getContent(), sb);
        if (n instanceof javafx.scene.control.TabPane) for (javafx.scene.control.Tab t : ((javafx.scene.control.TabPane) n).getTabs()) if (t.getContent() != null) collectTexts(t.getContent(), sb);
        if (n instanceof javafx.scene.control.SplitPane) for (Node ch : ((javafx.scene.control.SplitPane) n).getItems()) collectTexts(ch, sb);
    }

    static void save(WritableImage img, File f) throws IOException {
        int w = (int) img.getWidth(), h = (int) img.getHeight();
        java.awt.image.BufferedImage bi = new java.awt.image.BufferedImage(w, h, java.awt.image.BufferedImage.TYPE_INT_ARGB);
        PixelReader pr = img.getPixelReader();
        for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) bi.setRGB(x, y, pr.getArgb(x, y));
        f.getParentFile().mkdirs();
        javax.imageio.ImageIO.write(bi, "png", f);
    }
}
