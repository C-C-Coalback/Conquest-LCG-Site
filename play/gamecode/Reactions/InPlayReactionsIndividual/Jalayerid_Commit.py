async def jalayerid_commit(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) != "Warlord":
            player_owning_card.assign_damage_to_pos(planet_pos, unit_pos, 1)
            self.delete_reaction()
