async def nectavus_xi_commit(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
            if player_owning_card.get_damage_given_pos(planet_pos, unit_pos) > 0:
                player_owning_card.remove_damage_from_pos(planet_pos, unit_pos, 1, healing=True)
                self.delete_reaction()
