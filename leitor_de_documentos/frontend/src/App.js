import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [file, setFile] = useState(null);
  const [resultado, setResultado] = useState(null);
  const [erro, setErro] = useState('');
  const [carregando, setCarregando] = useState(false);
  const [idParaDeletar, setIdParaDeletar] = useState('');

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setResultado(null);
    setErro('');
  };

  const handleUpload = async () => {
    if (!file) {
      setErro('Selecione um arquivo.');
      return;
    }

    const formData = new FormData();
    formData.append('file', file);

    setCarregando(true);
    setErro('');
    setResultado(null);

    try {
      const response = await axios.post("http://localhost:8000/upload/", formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });
      setResultado(response.data);
    } catch (err) {
      setErro(err.response?.data?.error || 'Erro ao enviar o arquivo.');
    } finally {
      setCarregando(false);
    }
  };

  const handleDelete = async () => {
    if (!idParaDeletar) {
      setErro('Digite um ID para deletar.');
      return;
    }

    try {
      await axios.delete(`http://localhost:8000/delete/${idParaDeletar}`);
      alert(`Cupom com ID ${idParaDeletar} deletado com sucesso!`);
      setIdParaDeletar('');
      setErro('');
      if (resultado?.id === parseInt(idParaDeletar)) {
        setResultado(null);
      }
    } catch (err) {
      if (err.response?.status === 404) {
        setErro(`Cupom com ID ${idParaDeletar} não encontrado.`);
      } else {
        setErro('Erro ao deletar o cupom.');
      }
    }
  };

  return (
    <div className="container">
      <div className="card">
        <h1>Leitor de Cupons Fiscais</h1>
        <p className="subtitle">Envie uma imagem ou PDF de um cupom fiscal</p>

        <input type="file" onChange={handleFileChange} accept=".jpg,.jpeg,.png,.pdf" />
        <button onClick={handleUpload} disabled={carregando}>
          {carregando ? 'Processando...' : 'Enviar'}
        </button>

        {erro && <div className="error">{erro}</div>}

        {resultado && (
          <div className="resultado">
            <h2>Resultado</h2>
            <p><strong>Valor Total:</strong> {resultado.valor_total}</p>
            <p><strong>Data de Emissão:</strong> {resultado.data_emissao}</p>
            <p><strong>CNPJ:</strong> {resultado.cnpj}</p>
            {resultado.data_envio && (
              <p><strong>Data de Envio:</strong> {resultado.data_envio}</p>
            )}
            <p><strong>ID no Banco:</strong> {resultado.id}</p>

          </div>
        )}

        <div className="delete-section">
          <h2>Deletar Cupom por ID</h2>
          <input
            type="number"
            placeholder="Digite o ID do cupom"
            value={idParaDeletar}
            onChange={(e) => setIdParaDeletar(e.target.value)}
          />
          <button onClick={handleDelete} className="delete-button">
            Deletar por ID
          </button>
        </div>


      </div>
    </div>
  );
}

export default App;
