from ...Phases import DeployPhase

async def dark_allegiance(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if self.card_to_deploy is not None:
            if self.card_to_deploy.get_card_type() == "Attachment":
                await DeployPhase.deploy_card_routine_attachment(self, name, game_update_string)
                self.delete_reaction()
