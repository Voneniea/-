using System;                                                   //1
using System.Text;                                              //2
namespace SoftwareTestingLabsExamples01x03                      //3
{                                                               //4
    class Program                                               //5
    {                                                           //6
        //Метод, считающий сумму элементов массива
        static int sum(int[] x, int N)                          //7
        {                                                       //8
            int s = 0;                                          //9
            for (int i = 0; i < N; i++)                         //10
                s += x[i];                                      //11
            return s;                                           //12
        }                                                       //13
        //Метод для ввода целых чисел с клавиатуры
        static int ReadInt(string prompt)                       //14
        {                                                       //15
            Console.Write(prompt);                              //16
            int x = int.Parse(Console.ReadLine());              //17
            return x;                                           //18
        }                                                       //19
        static void Main(string[] args)                         //20
        {                                                       //21
            const int N = 10;                                   //22
            int[] a = new int[N] { 1, 3, -5, 0, 4, 6, -1, 9, 3, 2 };    //23
            //Найдем максимальный элемент массива
            int m = a[0];                                       //24
            for (int i = 1; i < N; i++)                         //25
                if (m < a[i])                                   //26
                    m = a[i];                                   //27
            Console.WriteLine(m);                               //28
            //Найдем сумму элементов массива
            int s;                                              //29
            s = sum(a, N);                                      //30
            Console.WriteLine(s);                               //31
            int z = s / m;                                      //32
            int k = 0;                                          //33
            for (int i = 0; i < N; i++)                         //34
                if (a[i] > z)                                   //35
                    k += a[i];                                  //36
                else
                    k -= a[i]; ; ;                              //37
            Console.WriteLine(k);                               //38
            int x, y;                                           //39
            x = ReadInt("");                                    //40
            y = ReadInt("");                                    //41
            s = 0;                                              //42
            while ((x != 0) && (x != 0))                        //43   
            {                                                   //44
                x--;                                            //45
                y--;                                            //46
                s += x + y;                                     //47
            }                                                   //48
            Console.WriteLine(s);                               //49
        }                                                       //50
    }                                                           //51
}                                                               //52
