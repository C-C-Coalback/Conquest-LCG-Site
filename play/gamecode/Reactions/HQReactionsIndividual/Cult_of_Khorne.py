async def cult_of_khorne(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if player_owning_card.get_damage_given_pos(planet_pos, unit_pos) > 0:
        player_owning_card.remove_damage_from_pos(planet_pos, unit_pos, 1)
        _, og_pla, og_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
        if og_pla == -2:
            primary_player.headquarters[og_pos].increase_damage(1)
            if primary_player.headquarters[og_pos].get_damage() > 1:
                self.reactions_needing_resolving[0].set_reaction_name("Cult of Khorne Attachment")
            else:
                self.delete_reaction()
        else:
            self.delete_reaction()
