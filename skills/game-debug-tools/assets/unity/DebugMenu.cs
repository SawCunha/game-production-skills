using System;
using System.Collections.Generic;
using System.Diagnostics;
using UnityEngine;

/// <summary>
/// Debug window for the editor and development builds. F1 opens and closes it.
/// Calls to Add and Watch are removed by the compiler from the final build.
/// </summary>
public static class DebugMenu
{
    [Conditional("UNITY_EDITOR"), Conditional("DEVELOPMENT_BUILD")]
    public static void Add(string group, string label, Action action)
    {
#if UNITY_EDITOR || DEVELOPMENT_BUILD
        Commands[(group, label)] = action;
#endif
    }

    [Conditional("UNITY_EDITOR"), Conditional("DEVELOPMENT_BUILD")]
    public static void Watch(string label, Func<string> read)
    {
#if UNITY_EDITOR || DEVELOPMENT_BUILD
        Values[label] = read;
#endif
    }

    /// <summary>Call it when the system that registered the commands is destroyed.</summary>
    [Conditional("UNITY_EDITOR"), Conditional("DEVELOPMENT_BUILD")]
    public static void Clear()
    {
#if UNITY_EDITOR || DEVELOPMENT_BUILD
        Commands.Clear();
        Values.Clear();
#endif
    }

#if UNITY_EDITOR || DEVELOPMENT_BUILD
    /// <summary>True after any command runs. Do not send score, achievements or telemetry from this match.</summary>
    public static bool Used { get; private set; }

    static readonly SortedDictionary<(string Group, string Label), Action> Commands = new();
    static readonly SortedDictionary<string, Func<string>> Values = new();

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
    static void Reset()
    {
        // Static fields survive between plays when domain reload is turned off.
        Commands.Clear();
        Values.Clear();
        Used = false;
    }

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
    static void Create()
    {
        var host = new GameObject("DebugMenu") { hideFlags = HideFlags.DontSave };
        UnityEngine.Object.DontDestroyOnLoad(host);
        host.AddComponent<DebugMenuWindow>();
    }

    static void Run(Action action)
    {
        Used = true;
        try { action(); }
        catch (Exception e) { UnityEngine.Debug.LogException(e); }
    }

    sealed class DebugMenuWindow : MonoBehaviour
    {
        static readonly float[] Speeds = { 0f, 0.25f, 1f, 4f };
        bool open;
        Vector2 scroll;

        void OnGUI()
        {
            // IMGUI events work with both the old and the new input system.
            var e = Event.current;
            if (e.type == EventType.KeyDown && e.keyCode == KeyCode.F1)
            {
                open = !open;
                e.Use();
            }
            if (Used) GUI.Label(new Rect(10, Screen.height - 25, 300, 20), "DEBUG USED IN THIS MATCH");
            if (!open) return;

            GUILayout.BeginArea(new Rect(10, 10, 320, Screen.height - 50), GUI.skin.box);
            scroll = GUILayout.BeginScrollView(scroll);

            GUILayout.BeginHorizontal();
            foreach (var speed in Speeds)
                if (GUILayout.Button("x" + speed)) Run(() => Time.timeScale = speed);
            GUILayout.EndHorizontal();

            foreach (var (label, read) in Values) GUILayout.Label(label + ": " + Read(read));

            string group = null;
            // A copy, because a command can load a scene and register others.
            foreach (var (key, action) in new List<KeyValuePair<(string Group, string Label), Action>>(Commands))
            {
                if (key.Group != group) GUILayout.Label("- " + (group = key.Group));
                if (GUILayout.Button(key.Label)) Run(action);
            }

            GUILayout.EndScrollView();
            GUILayout.EndArea();
        }

        static string Read(Func<string> read)
        {
            // The object behind the value may have been destroyed with the scene.
            try { return read(); }
            catch (Exception e) { return e.GetType().Name; }
        }
    }
#endif
}
