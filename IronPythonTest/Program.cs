using IronPython.Hosting;

namespace IronPythonTest;


class Program {
    static void Main(string[] args) {

        var engine = Python.CreateEngine();

        var script = engine.CreateScriptSourceFromFile("..\\..\\..\\main.py");

        var scope = engine.CreateScope();

        script.Execute(scope);
    }
    
    
    
}