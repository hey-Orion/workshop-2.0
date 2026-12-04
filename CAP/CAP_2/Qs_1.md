GitHub Actions: How does your CI pipeline work? Cover the trigger, the jobs and what makes it fail.

so my github actions work this way it works on corn it triggers the run on a certan time and when the job falise 
it completly stops the pipeline and prevent the bad data curuptuting the dbtable 
there are other triggers like run on push or pullrequest and 
these are the steps on my pipelin install, test, run, claenup 

Git / GitHub: Merge vs rebase? When would you use each?

so git is a version contrul tool and alongside github that give a ui with alot of feturs like debugging actions etc
so merge mergas two branches into one and keeps the history of both branches and rebase merges you commit histry on the tip and makes a clean merge between branches

Docker / Compose: Image vs container? What does Compose add?

docker image is a reed only bloueprint and contaner is which runs on that image you can run multipel contaners from one image and to manage running multiple contaners in orders and make sure every contaer runs in order 

Dataflow Sentinel: Walk me through the architecture in 5 minutes (Bronze to Silver to Gold, and the tools at each step).

So data flow is a data of pipeline it works on a middle in architecture and it is built for a Reliablity and automation and the pipeline tasks are fully testes  
Let's move through the layers 
So in metal in architecture we have three layers the brochure holes the raw data or the API data and the Silver layer holds the cleaned and organised data and the goal your have the final product the calculated market analytics data I use the pydantic for the gate keeping in dataflow for bad data in this start 
And it  automatically runs on github actions everyday certain time to also it is deployed on docker and airflow
Also have a dbt and bigquery layer in the for last for the calculations of the data 
And here are some other software which are used like pytest, sqlalcamy, compose sql neon (postgre) etc


Airflow: What happens when a task fails?

so in my airfow setup is a task false once with the help of retry ststem in airfow i make it retry two times with sucafant intervals and after that we can view the error dashboard and logs 

ETL vs ELT: When would you pick ELT over ETL?

etl is extact transform load and elt is extract load transform so i would cose elt over etl when i have to keep a tabel of recoreds for futher calculation and transformation but it warys based on the task 
so both are good in where they are needed 

Lake / warehouse / lakehouse: What problem does a lakehouse solve?

in short a lake is compose of raw uclenaned data a wherehouse have cleaned and sorted records and a lakehouse is a complation of both 
so lakehouse slovs the poblem of first is the lack storage with where house so it features the acid transfomation, schema enforcenment 
