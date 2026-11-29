async def adaptative_thorax_swarm(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    if hand_pos not in reaction.misc_player_storage:
        primary_player.aiming_reticle_coords_hand_2 = hand_pos
        reaction.misc_player_storage.append(hand_pos)
        if len(reaction.misc_player_storage) > 2:
            names_list = []
            i = 0
            while i < len(reaction.misc_player_storage):
                names_list.append(primary_player.cards[reaction.misc_player_storage[i]])
                primary_player.remove_card_from_hand(reaction.misc_player_storage[i])
                primary_player.deck.append(names_list[i])
                j = i + 1
                while j < len(reaction.misc_player_storage):
                    if reaction.misc_player_storage[j] > reaction.misc_player_storage[i]:
                        reaction.misc_player_storage[j] = reaction.misc_player_storage[j] - 1
                    j = j + 1
                i = i + 1
            cards_removed = ", ".join(names_list)
            await self.send_update_message("Cards put on bottom of deck: " + cards_removed)
            for _ in range(len(reaction.misc_player_storage)):
                primary_player.draw_card()
            primary_player.aiming_reticle_coords_hand = None
            primary_player.aiming_reticle_coords_hand_2 = None
            if primary_player.search_hand_for_card("Adaptative Thorax Swarm"):
                self.create_reaction("Adaptative Thorax Swarm", primary_player.name_player,
                                        (int(primary_player.number), -1, -1))
            self.delete_reaction()
