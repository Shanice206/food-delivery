import { useState } from "react"
import axios from axios
import {link,useNavigate} from 'react-router-dom'


const Signup= () =>{
// declaration of states
const[username,setUsername]=useState("")
const[email,setEmail]=useState("")
const[phone,setPhone]=useState("")
const[password,setPassword]=useState("")



const[loading,setLoading]=useState("")
const[success,setSuccess]=useState("")
const[error,setError]=useState("")

const handlesubmit=async(e)={
   e.preventDefault()



// setloading
setLoading=("Please wait to access Shan's Food Market")


const formData=new FormData()
formData.append("username",username)
formData.append("email",email)
formData.append("phone",phone)
formData.append("password",password)


try {
    const response=await.axios.post("http://mambashanice.alwaysdata.net/api/signin",formData")
    setSuccess(response.data.message)
    setLoading("")
    console.log(response)

else{
    setLoading("")
    setError(response.data.message)
}
    
} catch (error) {
    setError(error.message)
    setLoading("")
}
}
return(
    <div className="row-mt-4 justify-content-center">
        <div className="col-md-6 card shadow p-4">
            <h1>Sign Up</h1>

            {/* state binding */}
            <h2 className="text-primary">{loading}</h2>
            <h2 className="text-success">{success}</h2>
            <h2 className="text-danger">{error}</h2>

            {/* form */}
            <form action="" onSubmit={handlesubmit}>
                <input type="text" placeholder="Username" className="form-control" onChange={(e)=>setUsername(e.target.value)}required /> <br />
                <input type="email" placeholder="Email" className="form-control" onChange={(e)=>setEmail(e.target.value)}required /> <br/>
                <input type="phone" placeholder="Contact" className="form-control" onChange={(e)=>setPhone(e.target.value)}required/> <br/>
                <input type="password" placeholder="Password" className="form-control" onChange={(e)=>setPassword(e.target.value)} required />
                Already have an account<br/>
                <Link to="Sign In">Signin</Link>
            </form>
         
        </div>
    </div>
)
}
 export default Signup