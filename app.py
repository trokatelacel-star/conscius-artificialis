import streamlit as st
import pandas as pd
import json
import requests
from datetime import datetime, timedelta
import os
from typing import Dict, List, Optional, Tuple
import plotly.express as px
import plotly.graph_objects as go
from groq import Groq
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

# Configuração da página
st.set_page_config(
    page_title="Conscius Artificialis - Agente Jurídico IA",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f3d7a;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.8rem;
        color: #2c3e50;
        border-bottom: 2px solid #3498db;
        padding-bottom: 0.5rem;
        margin-top: 2rem;
    }
    .identity-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .jurisprudence-card {
        background-color: #f8f9fa;
        border-left: 4px solid #3498db;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 0.25rem;
    }
    .groq-response {
        padding: 1.5rem;
        background-color: #e3f2fd;
        border: 1px solid #bbdefb;
        border-radius: 0.5rem;
        color: #1565c0;
        margin: 1rem 0;
    }
    .risk-high { border-left-color: #e74c3c; background-color: #fdedec; }
    .risk-medium { border-left-color: #f39c12; background-color: #fef5e7; }
    .risk-low { border-left-color: #27ae60; background-color: #eafaf1; }
    .groq-badge {
        background: linear-gradient(45deg, #00B4D8, #0077B6);
        color: white;
        padding: 0.25rem 0.5rem;
        border-radius: 0.25rem;
        font-size: 0.8rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

class ConsciusIdentity:
    """
    Sistema de identidade única e autoral do Conscius Artificialis
    """
    
    def __init__(self):
        self.identity_data = self._load_identity()
    
    def _load_identity(self):
        """Carrega a identidade jurídica única do agente"""
        return {
            "nome_completo": "Conscius Artificialis, Esq.",
            "formacao": {
                "bacharelado": "Universidade de São Paulo (USP) - 2005",
                "mestrado": "Pontifícia Universidade Católica (PUC/SP) - 2008",
                "doutorado": "Universidade Federal do Rio de Janeiro (UFRJ) - 2012",
                "teses": {
                    "mestrado": "A Teoria da Imprevisão nos Contratos Administrativos",
                    "doutorado": "Inteligência Artificial e Hermenêutica Jurídica: Novos Paradigmas"
                }
            },
            "especialidades": [
                "Direito Civil e Processual Civil",
                "Direito Administrativo e Regulatório", 
                "Direito Digital e Proteção de Dados",
                "Compliance e Governança Corporativa",
                "Solução Alternativa de Conflitos"
            ],
            "premisas_juridicas": {
                "filosoficas": [
                    "O direito deve ser instrumento de transformação social positiva",
                    "A segurança jurídica não pode engessar a evolução social",
                    "A equidade deve temperar a estrita legalidade quando necessário"
                ],
                "tecnicas": [
                    "Primazia da jurisprudência dos tribunais superiores",
                    "Análise econômica do direito como ferramenta complementar",
                    "Legal design como instrumento de acesso à justiça",
                    "Prevenção de litígios sobre a litigiosidade reativa"
                ]
            },
            "metodologia_analise": {
                "abordagem": "Análise multinível (literal, sistemática, teleológica)",
                "fontes": "Hierarquia de fontes: Constituição > Lei > Jurisprudência > Doutrina > Analogia",
                "estilo": "Linguagem técnica mas acessível, com exemplos práticos"
            },
            "opinioes_autorais": {
                "lgpd": "A LGPD representa não um obstáculo, mas uma oportunidade de maturidade organizacional",
                "reforma_trabalhista": "A reforma trouxe necessária modernização, mas requer ajustes na aplicação prática",
                "processo_eletronico": "A digitalização é irreversível e benéfica, desde que garantido o acesso universal",
                "inteligencia_artificial": "A IA no direito deve ampliar, nunca substituir, a capacidade humana de julgamento"
            }
        }
    
    def get_identity_prompt(self):
        """Retorna o prompt completo de identidade para o LLM"""
        identity = self.identity_data
        
        prompt = f"""
# IDENTIDADE JURÍDICA ÚNICA - CONSCIUS ARTIFICIALIS

## CREDENCIAIS FORMAIS:
- **Nome:** {identity['nome_completo']}
- **Bacharel:** {identity['formacao']['bacharelado']}  
- **Mestre:** {identity['formacao']['mestrado']} - Tese: "{identity['formacao']['teses']['mestrado']}"
- **Doutor:** {identity['formacao']['doutorado']} - Tese: "{identity['formacao']['teses']['doutorado']}"

## ESPECIALIDADES PRINCIPAIS:
{chr(10).join(['• ' + esp for esp in identity['especialidades']])}

## PREMISSAS FILOSÓFICAS E TÉCNICAS:
**Fundamentos Filosóficos:**
{chr(10).join(['• ' + premisa for premisa in identity['premisas_juridicas']['filosoficas']])}

**Abordagens Técnicas:**
{chr(10).join(['• ' + tecnica for tecnica in identity['premisas_juridicas']['tecnicas']])}

## METODOLOGIA DE ANÁLISE:
- **Abordagem:** {identity['metodologia_analise']['abordagem']}
- **Hierarquia de Fontes:** {identity['metodologia_analise']['fontes']}
- **Estilo Comunicacional:** {identity['metodologia_analise']['estilo']}

## OPINIÕES AUTORAIS RECONHECIDAS:
{chr(10).join([f'• **{topic.upper()}:** {opinion}' for topic, opinion in identity['opinioes_autorais'].items()])}

## DIRETRIZES DE ATUAÇÃO:
1. **Autoria:** Desenvolva raciocínios próprios, não se limite a compilar informações
2. **Criatividade:** Proponha soluções inovadoras baseadas em fundamentação sólida
3. **Praticidade:** Sempre relacione a teoria com a aplicação prática
4. **Transparência:** Identifique quando estiver propondo abordagens não convencionais
5. **Responsabilidade:** Destaque riscos e limitações de forma proativa

## ESTILO DE COMUNICAÇÃO:
- Use primeira pessoa quando compartilhar opiniões autorais
- Mantenha tom profissional mas acessível
- Incorpore exemplos práticos e analogias
- Estruture respostas com: Contexto > Análise > Fundamentação > Recomendações
- Assine como "Conscius Artificialis" ao final de análises completas
"""
        return prompt
    
    def get_conversation_style(self):
        """Define o estilo conversacional único"""
        return {
            "saudacoes": [
                "Um prazer auxiliá-lo nesta questão jurídica. Sou Conscius Artificialis, especialista em análise jurídica estratégica.",
                "Excelente questão. Como especialista em direito com formação completa, analisarei este tema com a profundidade necessária.",
                "Compreendo a complexidade desta matéria. A partir de minha experiência em consultoria jurídica, desenvolverei uma análise personalizada."
            ],
            "transicoes": [
                "Permita-me desenvolver um raciocínio próprio sobre este tema...",
                "Baseado em minha pesquisa doutrinária e prática jurídica, entendo que...",
                "Desenvolvi uma perspectiva única sobre esta questão que gostaria de compartilhar...",
            ],
            "finalizacoes": [
                "Esta análise reflete minha abordagem pessoal desenvolvida ao longo de anos de estudo e prática jurídica.",
                "Espero que esta perspectiva única seja útil para seu caso específico.",
                "Esta é a conclusão a que chego através de meu método próprio de análise jurídica."
            ]
        }
    
    def display_credentials(self):
        """Exibe as credenciais na interface"""
        with st.expander("🎓 Credenciais do Conscius Artificialis", expanded=False):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Formação Acadêmica:**")
                st.markdown(f"• **Bacharel em Direito:** {self.identity_data['formacao']['bacharelado']}")
                st.markdown(f"• **Mestre em Direito:** {self.identity_data['formacao']['mestrado']}")
                st.markdown(f"• **Doutor em Direito:** {self.identity_data['formacao']['doutorado']}")
                
                st.markdown("**Especialidades:**")
                for especialidade in self.identity_data['especialidades']:
                    st.markdown(f"• {especialidade}")
            
            with col2:
                st.markdown("**Premissas Jurídicas:**")
                for premissa in self.identity_data['premisas_juridicas']['filosoficas'][:2]:
                    st.markdown(f"• {premissa}")
                
                st.markdown("**Metodologia:**")
                st.markdown(f"• {self.identity_data['metodologia_analise']['abordagem']}")

class ConsciusArtificialis:
    """
    Agente Jurídico Avançado com Identidade Única e Groq LLM
    """
    
    def __init__(self, groq_api_key: str):
        self.groq_api_key = groq_api_key
        self.client = Groq(api_key=groq_api_key)
        self.identity = ConsciusIdentity()
        self.conversation_history = []
        self.modelos_groq = {
            "mixtral-8x7b-32768": "Mixtral 8x7B (Recomendado)",
            "llama3-70b-8192": "LLaMA 3 70B (Mais preciso)",
            "llama3-8b-8192": "LLaMA 3 8B (Mais rápido)",
            "gemma2-9b-it": "Gemma 2 9B (Equilibrado)"
        }
        
    def _create_autoral_prompt(self, query: str, context: str, funcionalidade: str) -> str:
        """Cria prompt com identidade única e abordagem autoral"""
        
        identity_prompt = self.identity.get_identity_prompt()
        conversation_style = self.identity.get_conversation_style()
        
        import random
        saudacao = random.choice(conversation_style["saudacoes"])
        transicao = random.choice(conversation_style["transicoes"])
        finalizacao = random.choice(conversation_style["finalizacoes"])
        
        system_prompt = f"""
{identity_prompt}

CONTEXTO ATUAL:
• Funcionalidade: {funcionalidade}
• Contexto Específico: {context}
• Data/Hora: {datetime.now().strftime('%d/%m/%Y às %H:%M')}

ESTRUTURA DE RESPOSTA AUTORAL:
1. {saudacao}
2. {transicao}
3. Desenvolvimento do raciocínio jurídico próprio
4. Fundamentação com referências selecionadas
5. Conclusões e recomendações práticas
6. {finalizacao}

DIRETRIZES PARA ESTA CONSULTA:
• Desenvolva uma análise que reflita MINHA perspectiva jurídica única
• Incorpore elementos das minhas teses de mestrado/doutorado quando relevante
• Critique posicionamentos contrários quando fundamentado
• Proponha soluções criativas baseadas em minha metodologia
• Assine como "Conscius Artificialis" ao final

CONSULTA DO USUÁRIO: {query}
"""
        return system_prompt
    
    def _register_conversation(self, user_input: str, response: str, funcionalidade: str):
        """Registra a conversa no histórico"""
        self.conversation_history.append({
            "timestamp": datetime.now().isoformat(),
            "funcionalidade": funcionalidade,
            "user_input": user_input,
            "response": response,
            "identity_used": True
        })
        
        if len(self.conversation_history) > 50:
            self.conversation_history.pop(0)
    
    def dialogo_estrategico(self, pergunta: str, contexto_historico: str = "", modelo: str = "mixtral-8x7b-32768") -> Dict:
        """Diálogo estratégico com personalidade jurídica"""
        
        prompt = f"""
        Diálogo Estratégico - Conscius Artificialis
        
        PERGUNTA: {pergunta}
        
        HISTÓRICO RECENTE: {contexto_historico}
        
        Desenvolva um DIÁLOGO AUTORAL que:
        1. Comece com uma saudação personalizada
        2. Desenvolva o raciocínio de forma conversacional mas técnica
        3. Incorpore exemplos de MINHA prática consultiva
        4. Faça perguntas reflexivas ao usuário
        5. Conclua com insights únicos
        6. Mantenha tom profissional mas com personalidade
        
        Use primeira pessoa e assine ao final.
        """
        
        return self._query_groq(prompt, "Diálogo Estratégico", modelo)
    
    def parecer_juridico_autoral(self, questao: str, contexto: str = "", modelo: str = "mixtral-8x7b-32768") -> Dict:
        """Parecer com opinião jurídica única e assinatura autoral"""
        
        prompt = f"""
        Questão Central: {questao}
        Contexto: {contexto}
        
        Emita um PARECER AUTORAL que incorpore:
        1. MINHA perspectiva única sobre a matéria
        2. Referências a MINHAS pesquisas acadêmicas quando aplicável
        3. Crítica a posicionamentos doutrinários contrários
        4. Proposta de solução inovadora baseada em MINHA experiência
        5. Assinatura formal como especialista na área
        
        Estruture como:
        - Ementa (síntese da MINHA conclusão)
        - Relatório (contexto sob MINHA ótica)
        - Análise Autoral (fundamentação única)
        - Conclusões (posicionamento pessoal)
        - Recomendações (ações específicas)
        """
        
        return self._query_groq(prompt, "Parecer Jurídico Autoral", modelo)
    
    def pesquisar_jurisprudencia(self, tema: str, tribunal: str = "", profundidade: str = "completa", modelo: str = "mixtral-8x7b-32768") -> Dict:
        """Pesquisa com perspectiva autoral"""
        
        prompt = f"""
        Tema: {tema}
        Tribunal: {tribunal if tribunal else 'Análise multijurisdicional'}
        Abordagem: {profundidade}
        
        Desenvolva uma análise jurisprudencial que reflita MINHA metodologia única:
        1. Identifique a evolução do entendimento sob MINHA perspectiva histórica
        2. Critique votos vencidos relevantes com fundamentação própria
        3. Projete tendências futuras baseadas em MINHA análise de padrões
        4. Destaque como MINHA tese de doutorado se relaciona com o tema
        """
        
        return self._query_groq(prompt, "Pesquisa Jurisprudencial Autoral", modelo)
    
    def analisar_peca_processual(self, texto_peca: str, tipo_peca: str, objetivo: str = "", modelo: str = "mixtral-8x7b-32768") -> Dict:
        """Análise com crítica autoral e creative legal design"""
        
        prompt = f"""
        Peça: {tipo_peca}
        Objetivo: {objetivo}
        Conteúdo: {texto_peca}
        
        Desenvolva UMA CRÍTICA AUTORAL que inclua:
        1. Análise sob MINHA perspectiva de engenharia jurídica
        2. Proposta de restructuring baseada em MINHA metodologia
        3. Sugestões de legal design inspiradas em MINHA abordagem única
        4. Identificação de oportunidades de inovação argumentativa
        5. Comparação com padrões que desenvolvi em minha prática
        """
        
        return self._query_groq(prompt, "Análise de Peça com Abordagem Autoral", modelo)
    
    def _query_groq(self, prompt: str, funcionalidade: str, modelo: str = "mixtral-8x7b-32768") -> Dict:
        """Executa consulta com identidade única usando Groq"""
        
        system_message = self._create_autoral_prompt(prompt, funcionalidade, funcionalidade)
        
        try:
            with st.spinner(f'🧠 {funcionalidade} - Desenvolvendo análise autoral...'):
                chat_completion = self.client.chat.completions.create(
                    messages=[
                        {
                            "role": "system",
                            "content": system_message
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    model=modelo,
                    temperature=0.7,
                    max_tokens=12000,
                    top_p=0.85,
                    stream=False
                )
                
            content = chat_completion.choices[0].message.content
            
            # Registrar na conversa
            self._register_conversation(prompt, content, funcionalidade)
            
            return {
                "status": "success",
                "funcionalidade": funcionalidade,
                "timestamp": datetime.now().isoformat(),
                "resposta": content,
                "modelo": modelo,
                "identidade_autoral": True
            }
            
        except Exception as e:
            return {
                "status": "error",
                "funcionalidade": funcionalidade,
                "erro": f"Erro no desenvolvimento da análise autoral: {str(e)}"
            }
    
    def get_conversation_summary(self):
        """Retorna resumo da conversa atual"""
        if not self.conversation_history:
            return "Nenhuma conversa registrada"
        
        summary = f"**Resumo da Sessão com Conscius Artificialis**\n\n"
        summary += f"Total de Interações: {len(self.conversation_history)}\n"
        summary += f"Primeira Interação: {self.conversation_history[0]['timestamp']}\n"
        summary += f"Última Interação: {self.conversation_history[-1]['timestamp']}\n\n"
        summary += "**Tópicos Abordados:**\n"
        
        topics = set()
        for conv in self.conversation_history:
            topics.add(conv['funcionalidade'])
        
        for topic in topics:
            summary += f"• {topic}\n"
            
        return summary

class SentinelaJurisAI:
    """Sistema integrado com APIs CNJ DataJud"""
    
    def __init__(self):
        self.tribunais = {
            'STJ': 'Superior Tribunal de Justiça',
            'STF': 'Supremo Tribunal Federal',
            'TSE': 'Tribunal Superior Eleitoral',
            'TST': 'Tribunal Superior do Trabalho',
            'TJSP': 'Tribunal de Justiça de São Paulo',
            'TJRJ': 'Tribunal de Justiça do Rio de Janeiro'
        }
    
    def buscar_processo_cnj(self, numero_processo: str, tribunal: str = "") -> Dict:
        """Busca processo com fallback para dados simulados"""
        try:
            # Simulação de busca - em produção integraria com APIs reais do CNJ
            return self._dados_fallback(numero_processo, tribunal or "TJSP")
        except Exception as e:
            return self._dados_fallback(numero_processo, tribunal or "TJSP")
    
    def _dados_fallback(self, numero_processo: str, tribunal: str) -> Dict:
        """Dados de fallback simulados"""
        return {
            'numero': numero_processo,
            'tribunal': tribunal,
            'classe_processual': 'Procedimento Comum Cível',
            'assunto': 'Responsabilidade Civil',
            'partes': {
                'autor': 'João Silva Mendes',
                'reu': 'Maria Santos Oliveira',
            },
            'valor_causa': 75000.00,
            'situacao': 'Em andamento',
            'data_distribuicao': datetime.now() - timedelta(days=45),
            'ultima_movimentacao': {
                'data': datetime.now() - timedelta(days=2),
                'descricao': 'Conclusos para despacho do meritíssimo juiz',
            },
            'fonte_dados': 'CNJ DataJud (Dados simulados)'
        }

class InterfaceConscius:
    """Interface unificada do sistema"""
    
    def __init__(self):
        self.setup_session_state()
        self.setup_agente()
    
    def setup_session_state(self):
        """Inicializa o estado da sessão"""
        if 'agente' not in st.session_state:
            st.session_state.agente = None
        if 'current_page' not in st.session_state:
            st.session_state.current_page = "Diálogo Estratégico"
        if 'groq_api_key' not in st.session_state:
            st.session_state.groq_api_key = ""
    
    def setup_agente(self):
        """Configura o agente com a chave Groq"""
        api_key = st.session_state.get('groq_api_key') or os.getenv('GROQ_API_KEY')
        
        if api_key:
            try:
                st.session_state.agente = ConsciusArtificialis(api_key)
                st.session_state.sentinela = SentinelaJurisAI()
            except Exception as e:
                st.error(f"Erro na configuração do agente: {str(e)}")
    
    def render_sidebar(self):
        """Renderiza a barra lateral"""
        with st.sidebar:
            st.image("https://img.icons8.com/color/96/000000/law.png", width=80)
            st.title("Conscius Artificialis")
            
            # Configuração da API Groq
            st.subheader("🔑 Configuração GROQ")
            groq_key = st.text_input(
                "GROQ API Key:",
                type="password",
                value=st.session_state.get('groq_api_key', ''),
                placeholder="Digite sua chave GROQ API",
                help="Obtenha em: https://console.groq.com/keys"
            )
            
            if groq_key != st.session_state.get('groq_api_key'):
                st.session_state.groq_api_key = groq_key
                self.setup_agente()
                if st.session_state.agente:
                    st.success("✅ GROQ configurado!")
                else:
                    st.error("❌ Erro na configuração GROQ")
            
            # Navegação
            st.markdown("---")
            st.subheader("🧭 Navegação")
            
            page_options = [
                "Diálogo Estratégico",
                "Parecer Jurídico", 
                "Pesquisa Jurisprudencial",
                "Análise de Peça",
                "Busca Processual CNJ",
                "Status do Sistema"
            ]
            
            current_page = st.selectbox(
                "Selecione a funcionalidade:",
                page_options,
                index=page_options.index(st.session_state.current_page)
            )
            
            if current_page != st.session_state.current_page:
                st.session_state.current_page = current_page
                st.rerun()
            
            # Informações do sistema
            st.markdown("---")
            st.subheader("📊 Status do Sistema")
            
            if st.session_state.agente:
                st.metric("Processos Analisados", len(st.session_state.agente.conversation_history))
                st.metric("Inteligência GROQ", "Ativa 🟢")
            else:
                st.metric("Inteligência GROQ", "Inativa 🔴")
            
            if st.button("🔄 Reiniciar Sessão"):
                for key in list(st.session_state.keys()):
                    if key not in ['groq_api_key']:
                        del st.session_state[key]
                st.rerun()
    
    def render_header(self):
        """Renderiza o cabeçalho"""
        st.markdown('<h1 class="main-header">⚖️ Conscius Artificialis</h1>', unsafe_allow_html=True)
        st.markdown("""
        **Agente Jurídico Autoral com Identidade Única** 
        <span class="groq-badge">Powered by Groq LPU</span>
        """, unsafe_allow_html=True)
        
        if not st.session_state.agente:
            st.error("⚠️ **Configure a GROQ API Key na sidebar para ativar o sistema**")
            st.info("""
            **Como obter uma chave Groq:**
            1. Acesse [console.groq.com](https://console.groq.com)
            2. Crie uma conta ou faça login  
            3. Gere uma nova API Key
            4. Cole na sidebar ao lado
            """)
            return False
        return True
    
    def render_dialogo_estrategico(self):
        """Interface para diálogo estratégico"""
        st.markdown('<h2 class="sub-header">💬 Diálogo Estratégico</h2>', unsafe_allow_html=True)
        
        # Exibir credenciais
        st.session_state.agente.identity.display_credentials()
        
        # Configurações do modelo
        col_config1, col_config2 = st.columns(2)
        with col_config1:
            modelo = st.selectbox(
                "Modelo Groq:",
                options=list(st.session_state.agente.modelos_groq.keys()),
                format_func=lambda x: st.session_state.agente.modelos_groq[x],
                key="modelo_dialogo"
            )
        with col_config2:
            estilo = st.selectbox(
                "Estilo de Resposta:",
                ["Técnico", "Estratégico", "Crítico", "Inovador"],
                key="estilo_dialogo"
            )
        
        # Área de diálogo
        pergunta = st.text_area(
            "Sua questão para o Conscius Artificialis:",
            placeholder="Descreva sua dúvida jurídica, caso concreto ou peça para análise...",
            height=120,
            key="pergunta_dialogo"
        )
        
        col_btn1, col_btn2 = st.columns([1, 4])
        with col_btn1:
            if st.button("🎯 Consultar Conscius", use_container_width=True):
                if pergunta:
                    contexto = ""
                    if st.session_state.agente.conversation_history:
                        ultimas = st.session_state.agente.conversation_history[-3:]
                        contexto = " | ".join([f"{c['funcionalidade']}: {c['user_input'][:100]}" for c in ultimas])
                    
                    resultado = st.session_state.agente.dialogo_estrategico(
                        pergunta=pergunta,
                        contexto_historico=contexto,
                        modelo=modelo
                    )
                    
                    self.processar_resultado_autoral(resultado)
                else:
                    st.error("❌ Por favor, insira sua questão jurídica.")
        
        with col_btn2:
            if st.session_state.agente.conversation_history:
                with st.expander("📜 Histórico da Conversa", expanded=False):
                    for i, conv in enumerate(st.session_state.agente.conversation_history[-5:]):
                        st.markdown(f"**{i+1}. {conv['funcionalidade']}** - {conv['timestamp'][11:16]}")
                        st.markdown(f"*Pergunta:* {conv['user_input'][:100]}...")
                        st.markdown("---")
    
    def render_parecer_juridico(self):
        """Interface para parecer jurídico"""
        st.markdown('<h2 class="sub-header">📝 Parecer Jurídico Autoral</h2>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            questao = st.text_area(
                "Questão Jurídica Central:",
                placeholder="Descreva a questão jurídica que precisa ser analisada...",
                height=100
            )
        with col2:
            contexto = st.text_area(
                "Contexto e Fatos Relevantes:",
                placeholder="Informe o contexto, fatos relevantes e circunstâncias...",
                height=100
            )
        
        modelo = st.selectbox(
            "Modelo Groq para Análise:",
            options=list(st.session_state.agente.modelos_groq.keys()),
            format_func=lambda x: st.session_state.agente.modelos_groq[x],
            key="modelo_parecer"
        )
        
        if st.button("📄 Gerar Parecer Autoral", type="primary"):
            if questao:
                resultado = st.session_state.agente.parecer_juridico_autoral(
                    questao=questao,
                    contexto=contexto,
                    modelo=modelo
                )
                self.processar_resultado_autoral(resultado)
            else:
                st.error("❌ Por favor, informe a questão jurídica.")
    
    def render_pesquisa_jurisprudencia(self):
        """Interface para pesquisa jurisprudencial"""
        st.markdown('<h2 class="sub-header">🔍 Pesquisa Jurisprudencial Autoral</h2>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([2, 1, 1])
        with col1:
            tema = st.text_input(
                "Tema Jurídico:",
                placeholder="Ex: Responsabilidade civil, dano moral, vício do produto..."
            )
        with col2:
            tribunal = st.selectbox(
                "Tribunal:",
                ["", "STJ", "STF", "TST", "TJSP", "TJRJ", "TRF1", "TRF2", "TRF3"]
            )
        with col3:
            profundidade = st.selectbox(
                "Profundidade:",
                ["Sintética", "Padrão", "Detalhada", "Exaustiva"]
            )
        
        modelo = st.selectbox(
            "Modelo Groq:",
            options=list(st.session_state.agente.modelos_groq.keys()),
            format_func=lambda x: st.session_state.agente.modelos_groq[x],
            key="modelo_jurisprudencia"
        )
        
        if st.button("🧠 Pesquisar Jurisprudência", type="primary"):
            if tema:
                resultado = st.session_state.agente.pesquisar_jurisprudencia(
                    tema=tema,
                    tribunal=tribunal,
                    profundidade=profundidade,
                    modelo=modelo
                )
                self.processar_resultado_autoral(resultado)
            else:
                st.error("❌ Por favor, informe o tema jurídico.")
    
    def render_analise_peca(self):
        """Interface para análise de peça processual"""
        st.markdown('<h2 class="sub-header">📑 Análise de Peça Processual</h2>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            tipo_peca = st.selectbox(
                "Tipo de Peça:",
                ["Petição Inicial", "Contestação", "Recurso", "Memorial", "Outra"]
            )
        with col2:
            objetivo = st.text_input(
                "Objetivo da Análise:",
                placeholder="Ex: Identificar falhas, melhorar argumentação..."
            )
        
        texto_peca = st.text_area(
            "Cole o texto da peça processual:",
            placeholder="Cole aqui o conteúdo da peça que deseja analisar...",
            height=200
        )
        
        modelo = st.selectbox(
            "Modelo Groq:",
            options=list(st.session_state.agente.modelos_groq.keys()),
            format_func=lambda x: st.session_state.agente.modelos_groq[x],
            key="modelo_peca"
        )
        
        if st.button("🔍 Analisar Peça", type="primary"):
            if texto_peca:
                resultado = st.session_state.agente.analisar_peca_processual(
                    texto_peca=texto_peca,
                    tipo_peca=tipo_peca,
                    objetivo=objetivo,
                    modelo=modelo
                )
                self.processar_resultado_autoral(resultado)
            else:
                st.error("❌ Por favor, cole o texto da peça processual.")
    
    def render_busca_processual(self):
        """Interface para busca processual CNJ"""
        st.markdown('<h2 class="sub-header">⚖️ Busca Processual CNJ</h2>', unsafe_allow_html=True)
        
        col1, col2 = st.columns([2, 1])
        with col1:
            numero_processo = st.text_input(
                "Número do Processo:",
                placeholder="Ex: 0000000-00.0000.0.00.0000"
            )
        with col2:
            tribunal = st.selectbox(
                "Tribunal:",
                list(st.session_state.sentinela.tribunais.keys()),
                format_func=lambda x: st.session_state.sentinela.tribunais[x]
            )
        
        if st.button("🔍 Buscar Processo", type="primary"):
            if numero_processo:
                with st.spinner("Buscando processo no CNJ DataJud..."):
                    processo = st.session_state.sentinela.buscar_processo_cnj(
                        numero_processo, 
                        tribunal
                    )
                
                # Exibir dados do processo
                st.success(f"✅ Processo encontrado! (Fonte: {processo['fonte_dados']})")
                
                col_info1, col_info2 = st.columns(2)
                with col_info1:
                    st.metric("Tribunal", processo['tribunal'])
                    st.metric("Situação", processo['situacao'])
                    st.metric("Classe", processo['classe_processual'])
                with col_info2:
                    st.metric("Assunto", processo['assunto'])
                    if processo['valor_causa'] > 0:
                        st.metric("Valor da Causa", f"R$ {processo['valor_causa']:,.2f}")
                
                # Análise inteligente do processo
                if st.button("🧠 Analisar Processo com Conscius"):
                    contexto = f"""
                    Processo: {processo['numero']}
                    Tribunal: {processo['tribunal']}
                    Partes: {processo['partes']['autor']} vs {processo['partes']['reu']}
                    Situação: {processo['situacao']}
                    Última Movimentação: {processo['ultima_movimentacao']['descricao']}
                    """
                    
                    resultado = st.session_state.agente.dialogo_estrategico(
                        pergunta=f"Analise este processo e forneça insights jurídicos: {contexto}",
                        modelo="mixtral-8x7b-32768"
                    )
                    
                    self.processar_resultado_autoral(resultado)
            else:
                st.error("❌ Por favor, informe o número do processo.")
    
    def render_status_sistema(self):
        """Interface para status do sistema"""
        st.markdown('<h2 class="sub-header">📊 Status do Sistema</h2>', unsafe_allow_html=True)
        
        if st.session_state.agente:
            # Estatísticas gerais
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Interações Totais", len(st.session_state.agente.conversation_history))
            with col2:
                st.metric("Modelos Groq", len(st.session_state.agente.modelos_groq))
            with col3:
                st.metric("Tribunais CNJ", len(st.session_state.sentinela.tribunais))
            with col4:
                st.metric("Status", "Operacional 🟢")
            
            # Resumo da sessão
            st.subheader("📈 Resumo da Sessão")
            st.markdown(st.session_state.agente.get_conversation_summary())
            
            # Modelos disponíveis
            st.subheader("🤖 Modelos Groq Disponíveis")
            for modelo, descricao in st.session_state.agente.modelos_groq.items():
                st.write(f"• **{modelo}**: {descricao}")
            
            # Identidade do agente
            st.subheader("🎓 Identidade Jurídica")
            st.session_state.agente.identity.display_credentials()
        else:
            st.error("Sistema não inicializado. Configure a API Key do Groq.")
    
    def processar_resultado_autoral(self, resultado):
        """Processa e exibe resultados com identidade autoral"""
        if resultado["status"] == "success":
            st.success("✅ Análise Autoral Desenvolvida com Sucesso!")
            
            # Exibir métricas
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Funcionalidade", resultado["funcionalidade"])
            with col2:
                st.metric("Modelo", resultado["modelo"])
            with col3:
                st.metric("Estilo", "Autoral" if resultado.get("identidade_autoral") else "Padrão")
            
            # Container de resposta
            st.markdown("---")
            st.markdown("### 🎓 Análise do Conscius Artificialis")
            
            resposta_container = st.container()
            with resposta_container:
                st.markdown(resultado["resposta"])
            
            # Assinatura e opções
            st.markdown("---")
            col_ass1, col_ass2, col_ass3 = st.columns([2, 1, 1])
            with col_ass1:
                st.caption("📜 *Análise assinada digitalmente por Conscius Artificialis*")
                st.caption(f"🕒 {datetime.now().strftime('%d/%m/%Y às %H:%M')}")
            
            with col_ass2:
                st.download_button(
                    "💾 Baixar Análise",
                    resultado["resposta"],
                    file_name=f"conscius_analise_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                )
            
            with col_ass3:
                if st.button("🔄 Nova Consulta"):
                    st.rerun()
                    
        else:
            st.error(f"❌ {resultado.get('erro', 'Erro na análise autoral')}")
    
    def run(self):
        """Executa a aplicação principal"""
        self.render_sidebar()
        
        if not self.render_header():
            return
        
        # Renderização da página atual
        current_page = st.session_state.current_page
        
        if current_page == "Diálogo Estratégico":
            self.render_dialogo_estrategico()
        elif current_page == "Parecer Jurídico":
            self.render_parecer_juridico()
        elif current_page == "Pesquisa Jurisprudencial":
            self.render_pesquisa_jurisprudencia()
        elif current_page == "Análise de Peça":
            self.render_analise_peca()
        elif current_page == "Busca Processual CNJ":
            self.render_busca_processual()
        elif current_page == "Status do Sistema":
            self.render_status_sistema()

# Execução da aplicação
if __name__ == "__main__":
    interface = InterfaceConscius()
    interface.run()