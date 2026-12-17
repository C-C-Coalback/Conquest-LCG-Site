async def vengeful_seraphim(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.get_number():
            if primary_player.spend_faith_given_pos(planet_pos, unit_pos, 1):
                num, pla, pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
                primary_player.ready_given_pos(pla, pos)
                self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                self.delete_reaction()
